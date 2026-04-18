const TagFilter = ({ tags, selectedTagIds, toggleTag }) => {
  if (tags.length === 0) return null;

  const isSelected = (id) => selectedTagIds.includes(id);

  return (
    <div className="group-filter">
      <p className="group-filter-title">Filter by tag</p>
      <div className="group-filter-list">
        {tags.map((tag) => (
          <button
            key={tag.id}
            className={`group-filter-chip ${isSelected(tag.id) ? "selected" : ""}`}
            onClick={() => toggleTag(tag.id)}
          >
            {tag.name}
          </button>
        ))}
      </div>
    </div>
  );
};

export default TagFilter;
