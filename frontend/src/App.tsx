import "@fontsource/roboto/300.css";
import "@fontsource/roboto/400.css";
import "@fontsource/roboto/500.css";
import "@fontsource/roboto/700.css";
import React from "react";
import {
  BrowserRouter as Router,
  Routes,
  Route,
} from "react-router-dom";
import { ThemeProvider, createTheme } from "@mui/material/styles";
import CssBaseline from "@mui/material/CssBaseline";
import MiniDrawer from "./components/SideBar";
import Cases from "./pages/cases/Cases";
import Dashboard from "./pages/dashboard/Dashboard";
import Evidences from "./pages/evidences/Evidences";
import CaseDetail from "./pages/cases/CaseDetail";
import Symbols from "./pages/symbols/Symbols";
import Yararules from "./pages/yararules/Yararules";
import Yararuleset from "./pages/yararulesets/Yararulesets";
import YararulesetDetail from "./pages/yararulesets/YararulesetsDetail";
import EvidenceDetail from "./pages/evidences/EvidenceDetails";
import { SnackbarProvider } from "./components/SnackbarProvider";

const darkTheme = createTheme({
  palette: {
    mode: "dark",
  },
});

const App: React.FC = () => {
  return (
    <ThemeProvider theme={darkTheme}>
      <CssBaseline />
      <Router>
        <Routes>
          <Route
            path="/"
            element={
              <SnackbarProvider>
                <MiniDrawer />
              </SnackbarProvider>
            }
          >
            <Route path="" element={<Dashboard />} />
            <Route path="cases" element={<Cases />} />
            <Route path="evidences" element={<Evidences />} />
            <Route path="symbols" element={<Symbols />} />
            <Route path="yararules" element={<Yararules />} />
            <Route path="yararulesets" element={<Yararuleset />} />
            <Route path="evidences/:id" element={<EvidenceDetail />} />
            <Route path="cases/:id" element={<CaseDetail />} />
            <Route path="yararulesets/:id" element={<YararulesetDetail />} />

          </Route>
        </Routes>
      </Router>
    </ThemeProvider>
  );
};

export default App;