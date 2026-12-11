// 探查当前会话：工程、板子、原理图、PCB。
// 入参：无
const safe = async (fn, fallback) => {
  try {
    return await fn();
  } catch (error) {
    return fallback;
  }
};

const info = await safe(() => eda.dmt_Project.getCurrentProjectInfo(), null);
const boards = await safe(() => eda.dmt_Board.getAllBoardsInfo(), []);
const schematics = await safe(() => eda.dmt_Schematic.getAllSchematicsInfo(), []);
const pcbs = await safe(() => eda.dmt_Pcb.getAllPcbsInfo(), []);

return {
  ok: true,
  hasProject: !!info,
  projectId: info ? info.uuid : null,
  documents: info ? info.data.map((doc) => doc.itemType + ':' + doc.name) : [],
  boards: boards.map((board) => ({ name: board.name, uuid: board.uuid })),
  schematics: schematics.map((sch) => ({
    name: sch.name,
    uuid: sch.uuid,
    parentBoardName: sch.parentBoardName || null,
    pages: (sch.page || []).map((page) => page.name),
  })),
  pcbs: pcbs.map((pcb) => ({
    name: pcb.name,
    uuid: pcb.uuid,
    parentBoardName: pcb.parentBoardName || null,
  })),
};
