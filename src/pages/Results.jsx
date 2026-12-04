import { useRef, useState } from "react";
import { Link, Navigate, useLocation, useNavigate } from "react-router-dom";
import html2canvas from "html2canvas";
import CupPreview from "../components/CupPreview";
import { getReceiptLines } from "../state/utils/drink";
import { addDrink } from "../state/utils/gallery";
import "./Results.css";

export default function Results() {
  const { state } = useLocation();
  const navigate = useNavigate();
  const shotRef = useRef(null);
  const [name, setName] = useState("");
  const [message, setMessage] = useState("");

  const drink = state?.drink;
  // Opened directly (or refreshed) with no drink: send them back to the builder
  if (!drink) return <Navigate to="/" replace />;

  function handleSave(e) {
    e.preventDefault();
    const trimmed = name.trim();
    if (!trimmed) {
      setMessage("Name your drink to add it to the gallery.");
      return;
    }
    const saved = addDrink({
      id: crypto.randomUUID(),
      name: trimmed,
      drink,
      createdAt: Date.now(),
    });
    if (saved) navigate("/gallery");
    else setMessage("Couldn't save. Browser storage is full or blocked.");
  }

  async function handleDownload() {
    try {
      const canvas = await html2canvas(shotRef.current, { backgroundColor: null, scale: 2 });
      const link = document.createElement("a");
      link.download = `${name.trim() || "my-drink"}.png`;
      link.href = canvas.toDataURL("image/png");
      link.click();
    } catch {
      setMessage("Couldn't create the image. Try again.");
    }
  }

  return (
    <main className="results">
      <div className="results__shot" ref={shotRef}>
        <CupPreview drink={drink} />
        <div className="receipt">
          <h2 className="receipt__name">{name.trim() || "Your drink"}</h2>
          <ul className="receipt__lines">
            {getReceiptLines(drink).map((line, i) => (
              <li key={i}>
                <span>{line.label}</span>
                <span>{line.value}</span>
              </li>
            ))}
          </ul>
          <p className="receipt__foot">Brewer Buds</p>
        </div>
      </div>

      <form className="results__form" onSubmit={handleSave}>
        <label htmlFor="drink-name">Drink name</label>
        <input
          id="drink-name"
          value={name}
          maxLength={40}
          onChange={(e) => setName(e.target.value)}
          placeholder="Sunday oat latte"
        />
        <div className="results__buttons">
          <button type="submit" className="primary">Add to gallery</button>
          <button type="button" onClick={handleDownload}>Download image</button>
          <Link to="/" className="link">Start over</Link>
        </div>
        {message && <p className="results__message" role="status">{message}</p>}
      </form>
    </main>
  );
}
