const GROUP_LABELS = {
  all: "All",
  itd: "ITD",
  itp: "ITP",
  piscine: "Piscine",
  sdc: "SDC",
  the_launch: "The Launch",
};

const GroupFilter = ({ groups, selectedGroup, setSelectedGroup }) => {
  if (groups.length <= 1) return null;

  return (
    <div className="group-filter">
      <p className="group-filter-title">Filter by group</p>
      <div className="group-filter-list">
        <button
          className={`group-filter-chip ${
            selectedGroup === null ? "selected" : ""
          }`}
          onClick={() => setSelectedGroup(null)}
        >
          All groups
        </button>
        {groups.map((g) => (
          <button
            key={g}
            className={`group-filter-chip ${
              selectedGroup === g ? "selected" : ""
            }`}
            onClick={() => setSelectedGroup(selectedGroup === g ? null : g)}
          >
            {GROUP_LABELS[g] ?? g}
          </button>
        ))}
      </div>
    </div>
  );
};

export default GroupFilter;
