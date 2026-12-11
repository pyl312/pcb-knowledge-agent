// 确保会话里有打开的工程：没有就新建并打开，已有则复用。
// 入参：{ friendlyName, projectName }
const { friendlyName, projectName } = __CLI__.args;

const sleep = (ms) => new Promise((resolve) => eda.sys_Timer.setTimeoutTimer('pcbk-' + Math.random(), ms, resolve));

// 在线工程的工程树是异步同步的，刚创建/刚打开时 getCurrentProjectInfo 可能返回空，
// 必须轮询等待，不能把首次空结果当作失败。
const waitCurrent = async (limit) => {
  const states = [];
  for (let i = 0; i < limit; i++) {
    const info = await eda.dmt_Project.getCurrentProjectInfo();
    if (info) return { info, states };
    states.push(i);
    await sleep(500);
  }
  return { info: null, states };
};

let { info, states } = await waitCurrent(2);
let created = false;

if (!info) {
  // 新开的无头会话处于冷启动，createProject 会直接返回空 UUID；
  // 先调用一次轻量接口并等待，让工作区完成初始化。
  await sleep(2000);
  for (let i = 0; i < 5; i += 1) {
    try {
      await eda.dmt_Schematic.getAllSchematicsInfo();
      break;
    } catch (error) {
      await sleep(1000);
    }
  }

  // 在线建工程偶发返回空 UUID（工作区忙时），重试四次。
  let projectId = null;
  let lastError = null;
  for (let attempt = 0; attempt < 4 && !projectId; attempt += 1) {
    try {
      projectId = await eda.dmt_Project.createProject(
        friendlyName,
        projectName,
        undefined,
        undefined,
        '由 PCB-K Agent 通过 invoke 创建',
      );
    } catch (error) {
      lastError = String(error && error.message ? error.message : error);
    }
    if (!projectId) await sleep(2000);
  }
  if (!projectId) {
    throw new Error(
      'createProject 四次都未返回工程 UUID（工程名可能与已有工程重复，或工作区未就绪）' +
        (lastError ? '：' + lastError : ''),
    );
  }

  if (!(await eda.dmt_Project.openProject(projectId))) {
    throw new Error('openProject 返回 false（projectId=' + projectId + '）');
  }
  if (!(await eda.dmt_Project.waitForReady())) {
    throw new Error('waitForReady 返回 false，工程树未就绪');
  }

  created = true;
  ({ info, states } = await waitCurrent(30));
  if (!info) throw new Error('新建工程后 15s 内仍读不到当前工程，轮询次数 ' + states.length);
}

return {
  ok: true,
  projectId: info.uuid,
  friendlyName: info.friendlyName,
  created,
  documents: (info.data || []).map((doc) => doc.itemType + ':' + doc.name),
};
