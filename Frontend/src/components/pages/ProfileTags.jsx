import { useEffect, useState } from "react";
import api from "../../api/axiosClient";

const ProfileTags = () => {
  const [allTags, setAllTags] = useState(null);
  const [selectedIds, setSelectedIds] = useState([]);
  const [savedMessage, setSavedMessage] = useState("");
  const [error, setError] = useState("");

  useEffect(() => {
    Promise.all([api.get("/api/tags/"), api.get("/api/profile/")])
      .then(([tagsRes, profileRes]) => {
        setAllTags(tagsRes.data);
        setSelectedIds((profileRes.data.tags || []).map((t) => t.id));
      })
      .catch(() => setError("Could not load tags"));
  }, []);

  const toggle = (id) => {
    setSavedMessage("");
    setSelectedIds((current) =>
      current.includes(id) ? current.filter((x) => x !== id) : [...current, id]
    );
  };

  const save = () => {
    api
      .patch("/api/profile/", { tag_ids: selectedIds })
      .then(() => setSavedMessage("Tags saved"))
      .catch(() => setError("Could not save tags"));
  };

  if (error) return <div role="alert">{error}</div>;
  if (allTags === null) return <div>Loading...</div>;

  return (
    <div className="booking-box booking-box-stacked">
      <div className="group-filter">
        <h1 className="group-filter-title">Your tags</h1>
        <p>Select the tags that describe you.</p>
        <div className="group-filter-list">
          {allTags.map((tag) => (
            <button
              key={tag.id}
              className={`group-filter-chip ${
                selectedIds.includes(tag.id) ? "selected" : ""
              }`}
              onClick={() => toggle(tag.id)}
            >
              {tag.name}
            </button>
          ))}
        </div>
        <div className="mt-3">
          <button className="btn-primary" onClick={save}>
            Save tags
          </button>
          {savedMessage && <span className="ml-3">{savedMessage}</span>}
        </div>
      </div>
    </div>
  );
};

export default ProfileTags;
