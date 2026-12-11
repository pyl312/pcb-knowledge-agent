// 打开已有工程（用于复用云端工程，避免每次新建）。
// 入参：{ projectUuid }
const { projectUuid } = __CLI__.args;

const sleep = (ms) => new Promise((resolve) => eda.sys_Timer.setTimeoutTimer('pcbk-' + Math.random(), ms, resolve));

// 新会话冷启动时 openProject 会返回 false，先预热再重试。
await sleep(2000);

let opened = false;
let lastError = null;
for (let attempt = 0; attempt < 5 && !opened; attempt += 1) {
  try {
    opened = await eda.dmt_Project.openProject(projectUuid);
  } catch (error) {
    lastError = String(error && error.message ? error.message : error);
  }
  if (!opened) await sleep(2000);
}
if (!opened) {
  throw new Error('openProject 五次都返回 false（工程 UUID 是否存在？）' + (lastError ? '：' + lastError : ''));
}

if (!(await eda.dmt_Project.waitForReady())) throw new Error('waitForReady 返回 false');

let info = null;
for (let i = 0; i < 20 && !info; i += 1) {
  info = await eda.dmt_Project.getCurrentProjectInfo();
  if (!info) await sleep(500);
}
if (!info) throw new Error('打开后 10s 内仍读不到当前工程');

return {
  ok: true,
  projectId: info.uuid,
  friendlyName: info.friendlyName,
  documents: (info.data || []).map((doc) => doc.itemType + ':' + doc.name),
};
