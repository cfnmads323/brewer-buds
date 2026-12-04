import { getLayers } from "../state/utils/drink";
import "src/components/CupPreview.css";

// Draws the stacked layers in the drink: used by builder, results and gallery
export default function CupPreview({ drink }) {
  return (
    <div className="cup-preview" role="img" aria-label="Your drink">
      {getLayers(drink).map((l) =>
        l.src ? (
          <img
            key={l.key}
            className={`layer layer-img layer-img--${l.kind}`}
            src={l.src}
            style={{ "--i": l.index ?? 0 }}
            alt=""
          />
        ) : (
          <div
            key={l.key}
            className={`layer layer--${l.kind}`}
            style={{ "--c": l.color, "--i": l.index ?? 0 }}
          />
        ),
      )}
    </div>
  );
}
