import { useReducer } from "react";
import { useNavigate } from "react-router-dom";
import BuilderCard from "../components/BuilderCard";
import { drinkReducer, initialDrink } from "../state/drinkReducer";
import "./Builder.css";

export default function Builder() {
  const [drink, dispatch] = useReducer(drinkReducer, initialDrink);
  const navigate = useNavigate();

  // The Results page reads the drink from router state
  function handleBrew() {
    navigate("/results", { state: { drink } });
  }

  return (
    <main className="builder-page">
      <BuilderCard drink={drink} dispatch={dispatch} onBrew={handleBrew} />
    </main>
  );
}