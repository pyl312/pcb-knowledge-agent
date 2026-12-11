// 确保工程里有原理图；优先选择已归属板子的原理图。
// 入参：{ boardName }
const { boardName } = __CLI__.args;

const info = await eda.dmt_Project.getCurrentProjectInfo();
if (!info) throw new Error('当前没有打开的工程');

let schematics = await eda.dmt_Schematic.getAllSchematicsInfo();
let created = false;

if (!schematics.length) {
  const uuid = await eda.dmt_Schematic.createSchematic(boardName);
  if (!uuid) throw new Error('createSchematic 未返回 UUID');
  if (!(await eda.dmt_Project.waitForReady())) throw new Error('waitForReady 返回 false');
  schematics = await eda.dmt_Schematic.getAllSchematicsInfo();
  created = true;
}

const target =
  schematics.find((sch) => boardName && sch.parentBoardName === boardName) ||
  schematics.find((sch) => !!sch.parentBoardName) ||
  schematics[0];

const pages = target.page || [];
if (!pages.length) throw new Error('原理图 ' + target.name + ' 没有图页');

return {
  ok: true,
  created,
  schematicUuid: target.uuid,
  schematicName: target.name,
  pageName: pages[0].name,
  parentBoardName: target.parentBoardName || null,
  allSchematics: schematics.map((sch) => sch.name),
};
