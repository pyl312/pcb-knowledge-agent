// 按立创编号逐个放置器件到原理图。
// 入参：{ boardName, parts: [{ designator, lcsc, x, y, rotation }] }
const { boardName, parts } = __CLI__.args;

const info = await eda.dmt_Project.getCurrentProjectInfo();
if (!info) throw new Error('当前没有打开的工程');

const schematics = await eda.dmt_Schematic.getAllSchematicsInfo();
const target =
  schematics.find((sch) => boardName && sch.parentBoardName === boardName) ||
  schematics.find((sch) => !!sch.parentBoardName) ||
  schematics[0];
if (!target) throw new Error('工程内没有原理图，请先执行 ensure_schematic');

const pages = target.page || [];
if (!pages.length) throw new Error('原理图 ' + target.name + ' 没有图页');
const pageName = pages[0].name;

const results = [];

for (const part of parts) {
  const record = {
    designator: part.designator || null,
    lcsc: part.lcsc,
    x: part.x,
    y: part.y,
    ok: false,
  };

  try {
    const device = await eda.lib_Device.getByLcscIds(part.lcsc);
    if (!device) {
      record.error = '立创库查无此编号';
      results.push(record);
      continue;
    }

    record.libraryName = device.name;
    record.description = device.description || null;

    const added = await eda.sch_SourcePrimitiveComponent.add({
      projectId: info.uuid,
      schematicName: target.name,
      pageName,
      libraryUuid: device.libraryUuid,
      name: device.name,
      x: part.x,
      y: part.y,
      designator: part.designator,
      rotation: part.rotation || 0,
    });

    if (!added || added.ok !== true) {
      record.error = JSON.stringify(added && added.error ? added.error : added);
      results.push(record);
      continue;
    }

    record.ok = true;
    record.primitiveId = added.value.primitiveId;
    record.designator = added.value.designator || part.designator;
  } catch (error) {
    record.error = String(error && error.message ? error.message : error);
  }

  results.push(record);
}

return {
  ok: true,
  projectId: info.uuid,
  schematicName: target.name,
  pageName,
  placed: results.filter((item) => item.ok).length,
  total: parts.length,
  results,
};
