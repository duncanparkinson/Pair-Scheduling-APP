import { useEffect, useState } from "react";
import api from "../../api/axiosClient";
import { ActionBtn } from "../elements/Button";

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
      <div className="profile-tags">
        <div>
          <h1 className="profile-tags-heading">Your tags</h1>
          <p className="profile-tags-subtitle">
            Select the tags that describe you.
          </p>
        </div>
        <div className="profile-tags-list">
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
        <div className="profile-tags-actions">
          <ActionBtn additionalBtnClass="btn-primary" onClick={save}>
            Save tags
          </ActionBtn>
          {savedMessage && (
            <span className="profile-tags-saved" role="status">
              {savedMessage}
            </span>
          )}
        </div>
      </div>
    </div>
  );
};

export default ProfileTags;
