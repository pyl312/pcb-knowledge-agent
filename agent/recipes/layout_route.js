// 先自动布局再自动布线，并保存文档。
// 入参：{ pcbUuid, layers }
const { pcbUuid, layers } = __CLI__.args;
if (!pcbUuid) throw new Error('缺少 pcbUuid');

const sleep = (ms) => new Promise((resolve) => eda.sys_Timer.setTimeoutTimer('pcbk-' + Math.random(), ms, resolve));

const tabId = await eda.dmt_EditorControl.openDocument(pcbUuid);
if (!tabId) throw new Error('打开 PCB 失败');
let ready = false;
for (let i = 0; i < 15 && !ready; i += 1) {
  ready = await eda.dmt_EditorControl.waitForDocumentReady(tabId);
  if (!ready) await sleep(1000);
}
if (!ready) throw new Error('PCB 文档 15s 未就绪');
if (!(await eda.dmt_EditorControl.activateDocument(tabId))) throw new Error('激活 PCB 失败');

// 没有板框时布局与布线会长时间不返回，先确认板框存在。
const polylineIds = await eda.pcb_PrimitivePolyline.getAllPrimitiveId();
let outlineCount = 0;
for (const id of polylineIds) {
  try {
    const item = await eda.pcb_PrimitivePolyline.get(id);
    if (item && item.getState_Layer && item.getState_Layer() === 11) outlineCount += 1;
  } catch (error) {
    // 单个图元读不到不影响整体判定
  }
}
if (outlineCount === 0) {
  throw new Error('PCB 上没有板框（层 11），布局与布线会挂起；请先执行 board_outline');
}

const layout = await eda.pcb_Document.autoLayout();
const routing = await eda.pcb_Document.autoRouting({
  layers: layers || [1, 2],
  cornerStyle: 0,
  optimization: 1,
});

let saved = null;
try {
  saved = await eda.pcb_Document.save();
} catch (error) {
  saved = 'save 失败：' + String(error && error.message ? error.message : error);
}

return {
  ok: true,
  outlineCount,
  layout: {
    success: layout && layout.success,
    placed: layout && layout.successComponentsCount,
    failed: (layout && layout.failedComponents) || [],
    durationMs: layout && layout.duration,
  },
  routing: {
    success: routing && routing.success,
    routedNets: routing && routing.successNetsCount,
    totalNets: routing && routing.totalNetsCount,
    failedNets: (routing && routing.failedNets) || [],
    durationMs: routing && routing.duration,
  },
  saved,
};
