// 在 PCB 上创建矩形板框（板框层必须用 Polyline 绘制）。
// 入参：{ pcbUuid, x, y, width, height }
const { pcbUuid, x, y, width, height } = __CLI__.args;

if (!pcbUuid) throw new Error('缺少 pcbUuid');
if ([x, y, width, height].some((value) => typeof value !== 'number')) {
  throw new Error('缺少板框参数 x / y / width / height（单位 10mil）');
}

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

const polygon = eda.pcb_MathPolygon.createPolygon([
  x, y,
  'L', x + width, y, x + width, y + height, x, y + height, x, y,
]);
const outline = await eda.pcb_PrimitivePolyline.create('', 11, polygon, 10, false);
if (!outline) throw new Error('创建板框返回空对象');

return {
  ok: true,
  primitiveId: outline.getState_PrimitiveId(),
  layer: outline.getState_Layer(),
  rect: { x, y, width, height },
};
