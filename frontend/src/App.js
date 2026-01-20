import { Provider } from "react-redux";
import { store } from "./redux/store";
import LogInteractionForm from "./components/LogInteractionForm";
import ChatInteraction from "./components/ChatInteraction";
import "./index.css";

export default function App() {
  return (
    <Provider store={store}>
      <div className="app-container">
        <div className="header">
          <h1>Log HCP Interaction</h1>
        </div>
        <div className="split-view">
          <div className="left-panel">
            <LogInteractionForm />
          </div>
          <div className="right-panel">
            <ChatInteraction />
          </div>
        </div>
      </div>
    </Provider>
  );
}
