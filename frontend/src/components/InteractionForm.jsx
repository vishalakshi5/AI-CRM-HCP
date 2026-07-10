import { useDispatch, useSelector } from "react-redux";
import { updateInteraction } from "../store/interactionSlice";

function InteractionForm() {
  const dispatch = useDispatch();

  const interaction = useSelector((state) => state.interaction);

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;

    dispatch(
      updateInteraction({
        [name]: type === "checkbox" ? checked : value,
      })
    );
  };

  return (
    <div className="form-container">
      <h2>Interaction Details</h2>

      <label>HCP Name</label>
      <input
        type="text"
        name="hcpName"
        value={interaction.hcpName}
        onChange={handleChange}
        placeholder="Dr. Smith"
      />

      <label>Interaction Date</label>
      <input
        type="date"
        name="date"
        value={interaction.date}
        onChange={handleChange}
      />

      <label>Products Discussed</label>
      <input
        type="text"
        name="products"
        value={interaction.products}
        onChange={handleChange}
        placeholder="Panadol, Dolo 650..."
      />

      <label>Sentiment</label>
      <select
        name="sentiment"
        value={interaction.sentiment}
        onChange={handleChange}
      >
        <option value="">Select</option>
        <option value="Positive">Positive</option>
        <option value="Neutral">Neutral</option>
        <option value="Negative">Negative</option>
      </select>

      <label>Brochures Shared</label>

<div className="brochure-options">
  <label>
    <input
      type="checkbox"
      checked={interaction.brochuresShared === true}
      onChange={() =>
        dispatch(
          updateInteraction({
            brochuresShared: true,
          })
        )
      }
    />
    Yes
  </label>

  <label>
    <input
      type="checkbox"
      checked={interaction.brochuresShared === false}
      onChange={() =>
        dispatch(
          updateInteraction({
            brochuresShared: false,
          })
        )
      }
    />
    No
  </label>
</div>

      <label>Notes</label>
      <textarea
        rows="4"
        name="notes"
        value={interaction.notes}
        onChange={handleChange}
        placeholder="Write notes..."
      />

      <label>Interaction Summary</label>
      <textarea
        rows="5"
        name="summary"
        value={interaction.summary || ""}
        onChange={handleChange}
        placeholder="AI generated summary..."
      />

      <button>Save Interaction</button>
    </div>
  );
}

export default InteractionForm;