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

const routeOnce = () => eda.pcb_Document.autoRouting({
  layers: layers || [1, 2],
  cornerStyle: 0,
  optimization: 1,
});

// 统计 DRC 分组里的违规数（顶层是类别，违规项在 list 里）。
const countNode = (node) => {
  const list = node && Array.isArray(node.list) ? node.list : [];
  return list.reduce((sum, child) => sum + (child && Array.isArray(child.list) ? countNode(child) : 1), 0);
};
const connectionErrors = async () => {
  const groups = await eda.pcb_Drc.check(true, false, true);
  if (!Array.isArray(groups)) return 0;
  return groups
    .filter((g) => g && g.name === 'Connection Error')
    .reduce((sum, g) => sum + countNode(g), 0);
};

let routing = await routeOnce();
let errorsAfterFirst = await connectionErrors();
let retried = false;

// 首次布线常留下个别焊盘断连（autoRouting 自报成功但 DRC 判 Connection Error），
// 清线后重布一次可消除；不清线直接重布无效（布线器认为已布通）。
if (errorsAfterFirst > 0) {
  await eda.pcb_Document.clearRouting();
  routing = await routeOnce();
  retried = true;
}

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
  connectionErrorsAfterFirstRoute: errorsAfterFirst,
  retried,
  saved,
};
