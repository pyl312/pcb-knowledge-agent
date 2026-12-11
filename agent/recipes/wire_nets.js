// 为每个引脚画一段带网络名的引出短线，靠网络名完成电气连通。
// 入参：{ nets: [{ net, pins: [{ designator, primitiveId, pin }] }] }
const { nets } = __CLI__.args;

const info = await eda.dmt_Project.getCurrentProjectInfo();
if (!info) throw new Error('当前没有打开的工程');

const schematics = await eda.dmt_Schematic.getAllSchematicsInfo();
const target = schematics.find((sch) => !!sch.parentBoardName) || schematics[0];
if (!target) throw new Error('工程内没有原理图');
const pages = target.page || [];
if (!pages.length) throw new Error('原理图 ' + target.name + ' 没有图页');

const base = { projectId: info.uuid, schematicName: target.name, pageName: pages[0].name };
const cache = {};

const pinsOf = async (primitiveId) => {
  if (!cache[primitiveId]) {
    const res = await eda.sch_SourcePin.getGeometry(Object.assign({ primitiveId }, base));
    cache[primitiveId] = res && res.ok ? res.value : [];
  }
  return cache[primitiveId];
};

const results = [];

for (const net of nets) {
  for (const ref of net.pins) {
    const record = { net: net.net, designator: ref.designator, pin: ref.pin, ok: false };
    try {
      const pins = await pinsOf(ref.primitiveId);
      const pin = pins.find((item) => item.pinNumber === ref.pin);
      if (!pin) {
        record.error = '引脚不存在：' + ref.pin;
        results.push(record);
        continue;
      }

      // 引出方向按引脚所在边计算，避免线段压过器件本体。
      const step = 40;
      let x2 = pin.x;
      let y2 = pin.y;
      if (pin.side === 'left') x2 = pin.x - step;
      else if (pin.side === 'right') x2 = pin.x + step;
      else if (pin.side === 'top') y2 = pin.y + step;
      else y2 = pin.y - step;

      const added = await eda.sch_SourcePrimitiveWire.add(
        Object.assign({ net: net.net, line: [pin.x, pin.y, x2, y2] }, base),
      );

      if (!added || added.ok !== true) {
        record.error = JSON.stringify(added && added.error ? added.error : added);
        results.push(record);
        continue;
      }

      record.ok = true;
      record.wireId = added.value.primitiveId;
      record.net = added.value.net || net.net;
      record.from = [pin.x, pin.y];
      record.to = [x2, y2];
    } catch (error) {
      record.error = String(error && error.message ? error.message : error);
    }
    results.push(record);
  }
}

return {
  ok: true,
  schematicName: target.name,
  pageName: pages[0].name,
  wired: results.filter((item) => item.ok).length,
  total: results.length,
  results,
};
