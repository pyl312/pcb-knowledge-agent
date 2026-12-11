// 确保存在 PCB，打开并激活文档，再从原理图强制导入变更。
// 入参：{ boardName }
const { boardName } = __CLI__.args;

const info = await eda.dmt_Project.getCurrentProjectInfo();
if (!info) throw new Error('当前没有打开的工程');

let pcbs = await eda.dmt_Pcb.getAllPcbsInfo();
let target =
  pcbs.find((pcb) => boardName && pcb.parentBoardName === boardName) ||
  pcbs.find((pcb) => !!pcb.parentBoardName) ||
  pcbs[0];

let created = false;
if (!target) {
  const uuid = await eda.dmt_Pcb.createPcb(boardName);
  if (!uuid) throw new Error('createPcb 未返回 UUID');
  if (!(await eda.dmt_Project.waitForReady())) throw new Error('waitForReady 返回 false');
  const detail = await eda.dmt_Pcb.getPcbInfo(uuid);
  target = detail || { uuid, name: null, parentBoardName: boardName || null };
  created = true;
}

const tabId = await eda.dmt_EditorControl.openDocument(target.uuid);
if (!tabId) throw new Error('打开 PCB 文档失败');
if (!(await eda.dmt_EditorControl.waitForDocumentReady(tabId))) throw new Error('PCB 文档未就绪');
if (!(await eda.dmt_EditorControl.activateDocument(tabId))) throw new Error('激活 PCB 文档失败');

const imported = await eda.pcb_Document.importChanges(undefined, true);

const ids = await eda.pcb_PrimitiveComponent.getAllPrimitiveId();
const components = ids.length ? await eda.pcb_PrimitiveComponent.get(ids) : [];
const designators = components
  .map((component) => (component && component.getState_Designator ? component.getState_Designator() : null))
  .filter(Boolean)
  .sort();

return {
  ok: true,
  created,
  pcbUuid: target.uuid,
  pcbName: target.name || null,
  boardName: target.parentBoardName || boardName || null,
  imported,
  componentCount: designators.length,
  designators,
};
