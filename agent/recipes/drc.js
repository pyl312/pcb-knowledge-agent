// 运行 PCB DRC，返回分组违规项与门禁布尔值。
// 入参：{ pcbUuid }
const { pcbUuid } = __CLI__.args;
if (!pcbUuid) throw new Error('缺少 pcbUuid');

const tabId = await eda.dmt_EditorControl.openDocument(pcbUuid);
if (!tabId) throw new Error('打开 PCB 文档失败');
if (!(await eda.dmt_EditorControl.waitForDocumentReady(tabId))) throw new Error('PCB 文档未就绪');
if (!(await eda.dmt_EditorControl.activateDocument(tabId))) throw new Error('激活 PCB 文档失败');

const groups = await eda.pcb_Drc.check(true, false, true);
const passed = await eda.pcb_Drc.check(true, false, false);
const flat = Array.isArray(groups) ? groups : [];

// 顶层数组长度是错误类别数，不是错误总数；违规项藏在 list 里，需要逐层累加。
const countNode = (node) => {
  const list = node && Array.isArray(node.list) ? node.list : [];
  return list.reduce(
    (sum, child) => sum + (child && Array.isArray(child.list) ? countNode(child) : 1),
    0,
  );
};

const summary = flat.map((group) => ({
  category: (group && (group.name || group.title || group.type)) || '未命名类别',
  count: countNode(group),
  sample: JSON.stringify(group).slice(0, 300),
}));

return {
  ok: true,
  passed: !!passed,
  categoryCount: flat.length,
  violationCount: summary.reduce((sum, item) => sum + item.count, 0),
  categories: summary,
  raw: flat,
};
