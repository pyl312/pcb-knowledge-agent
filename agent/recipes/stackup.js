// 设置铜箔层数并回读验证。
// 入参：{ pcbUuid, copperLayers }
const { pcbUuid, copperLayers } = __CLI__.args;
if (!pcbUuid) throw new Error('缺少 pcbUuid');
if (typeof copperLayers !== 'number') throw new Error('缺少 copperLayers');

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

// 启用的铜层 = SIGNAL 且 layerStatus === 1（图层列表始终返回全部 32 层，必须按启用状态过滤）。
const enabledCopper = async () => {
  const all = await eda.pcb_Layer.getAllLayers();
  return all
    .filter((layer) => layer.type === 'SIGNAL' && layer.layerStatus === 1)
    .map((layer) => ({ id: layer.id, name: layer.name }));
};

const before = await enabledCopper();
const setResult = await eda.pcb_Layer.setTheNumberOfCopperLayers(copperLayers);
const after = await enabledCopper();

// getStackup 反映物理叠层管理器（板厚/介质），与图层列表是两套数据；仅作记录。
let physical = null;
try {
  const stackup = await eda.pcb_Layer.getStackup();
  physical = {
    totalThickness: stackup.totalThickness,
    unit: stackup.unit,
    copper: stackup.layers.filter((l) => l.kind === 'copper').map((l) => l.layerName),
  };
} catch (error) {
  physical = String(error && error.message ? error.message : error);
}

return {
  ok: true,
  copperLayers,
  setResult,
  beforeCount: before.length,
  afterCount: after.length,
  enabledCopperLayers: after,
  physical,
};
