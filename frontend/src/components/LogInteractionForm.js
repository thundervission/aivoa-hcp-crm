import React from 'react';
import { useSelector } from 'react-redux';

export default function LogInteractionForm() {
  const { data } = useSelector((state) => state.interaction);

  const renderTags = (items) => {
    if (!items || !Array.isArray(items) || items.length === 0) return <span className="empty-text">No items added.</span>;
    return items.map((item, idx) => (
      <span key={idx} className="tag">
        {item}
      </span>
    ));
  };

  return (
    <div className="log-interaction-form">
      <div className="form-section">
        <h3 className="form-title">Interaction Details</h3>

        <div className="form-row">
          <div className="form-group">
            <label>HCP Name</label>
            <input
              type="text"
              className="form-control"
              value={data.hcp_name}
              readOnly
              placeholder="Search or select HCP..."
            />
          </div>
          <div className="form-group">
            <label>Interaction Type</label>
            <input
              type="text"
              className="form-control"
              value={data.interaction_type}
              readOnly
            />
          </div>
        </div>

        <div className="form-row">
          <div className="form-group">
            <label>Date</label>
            <input
              type="text"
              className="form-control"
              value={data.date}
              readOnly
              placeholder="DD-MM-YYYY"
            />
          </div>
          <div className="form-group">
            <label>Time</label>
            <input
              type="text"
              className="form-control"
              value={data.time}
              readOnly
              placeholder="HH:MM"
            />
          </div>
        </div>

        <div className="form-group">
          <label>Attendees</label>
          <input
            type="text"
            className="form-control"
            value={data.attendees}
            readOnly
            placeholder="Enter names or search..."
          />
        </div>

        <div className="form-group" style={{ marginTop: '1rem' }}>
          <label>Topics Discussed</label>
          <textarea
            className="form-control"
            value={data.topics_discussed}
            readOnly
            placeholder="Enter key discussion points..."
          />
        </div>
      </div>

      <div className="form-section">
        <h3 className="form-title">Materials Shared / Samples Distributed</h3>

        <div className="form-group">
          <label>Materials Shared</label>
          <div className="tag-container">
            {renderTags(data.materials_shared)}
          </div>
        </div>

        <div className="form-group" style={{ marginTop: '1rem' }}>
          <label>Samples Distributed</label>
          <div className="tag-container">
            {renderTags(data.samples_distributed)}
          </div>
        </div>
      </div>

      <div className="form-section">
        <h3 className="form-title">Observed/Inferred HCP Sentiment</h3>
        <div className="sentiment-group">
          <label className="sentiment-option">
            <input
              type="radio"
              checked={data.sentiment === "Positive"}
              readOnly
            />
            Positive
          </label>
          <label className="sentiment-option">
            <input
              type="radio"
              checked={data.sentiment === "Neutral"}
              readOnly
            />
            Neutral
          </label>
          <label className="sentiment-option">
            <input
              type="radio"
              checked={data.sentiment === "Negative"}
              readOnly
            />
            Negative
          </label>
        </div>
      </div>

      <div className="form-section">
        <h3 className="form-title">Outcomes</h3>
        <div className="form-group">
          <textarea
            className="form-control"
            value={data.outcomes}
            readOnly
            placeholder="Key outcomes or agreements..."
          />
        </div>
      </div>

      <div className="form-section">
        <h3 className="form-title">Follow-up Actions</h3>
        <div className="form-group">
          <div className="tag-container" style={{ flexDirection: 'column', alignItems: 'flex-start' }}>
            {(!data.follow_up_actions || data.follow_up_actions.length === 0)
              ? <span className="empty-text">No actions yet...</span>
              : data.follow_up_actions.map((action, i) => (
                <div key={i} style={{ padding: '0.25rem 0' }}>+ {action}</div>
              ))
            }
          </div>
        </div>
      </div>

    </div>
  );
}
