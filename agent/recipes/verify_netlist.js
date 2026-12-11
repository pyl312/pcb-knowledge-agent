// 打开原理图图页并回读网表，按位号返回每个引脚的网络名。
// 入参：{ schematicUuid }
const { schematicUuid } = __CLI__.args;

const sch = await eda.dmt_Schematic.getSchematicInfo(schematicUuid);
const page = sch && sch.page ? sch.page[0] : null;
if (!page) throw new Error('原理图没有图页');

const tabId = await eda.dmt_EditorControl.openDocument(page.uuid);
if (!tabId) throw new Error('打开图页失败');
if (!(await eda.dmt_EditorControl.waitForDocumentReady(tabId))) throw new Error('图页未就绪');

// 网表异步刷新，写入后通常需要约 1 秒。
await new Promise((resolve) => eda.sys_Timer.setTimeoutTimer('pcbk-' + Math.random(), 1500, resolve));

const raw = await eda.sch_Netlist.getNetlist();
const data = JSON.parse(raw);

const pins = {};
let pinCount = 0;
for (const component of Object.values(data.components || {})) {
  const designator = component.props ? component.props.Designator : null;
  if (!designator) continue;
  pins[designator] = {};
  for (const [key, pin] of Object.entries(component.pinInfoMap || {})) {
    pins[designator][key] = pin.net || '';
    pinCount += 1;
  }
}

return { ok: true, pageName: page.name, componentCount: Object.keys(pins).length, pinCount, pins };
