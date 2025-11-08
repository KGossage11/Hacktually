import { BrowserRouter as Router, Routes, Route, Navigate, Link } from "react-router-dom";
import "./App.css";
import HeatMap1 from "./components/HeatMap1";
import HeatMap2 from "./components/HeatMap2";
import HeatMap3 from "./components/HeatMap3";

function App() {
  return (
    <Router>
      <div className="App">
        <header className="app-header">
          <h1 className="app-title">Nyaa Nyaa Ambulance</h1>
          <nav className="tab-bar">
            <Link className="tab" to="/map1">Heat Map 1</Link>
            <Link className="tab" to="/map2">Heat Map 2</Link>
            <Link className="tab" to="/map3">Combined Map</Link>
          </nav>
        </header>

      <main className="main-content">
          <Routes>
            <Route path="/" element={<Navigate to="/map1" replace />} />
            <Route path="/map1" element={<HeatMap1 />} />
            <Route path="/map2" element={<HeatMap2 />} />
            <Route path="/map3" element={<HeatMap3 />} />
          </Routes>
        </main>
      </div>
    </Router>
  );
}

export default App;
