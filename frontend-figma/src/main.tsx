import React from "react";
import ReactDOM from "react-dom/client";
import "./styles/index.css";
import ConverterTool from "./app/components/ConverterTool";

ReactDOM.createRoot(document.getElementById("root") as HTMLElement).render(
  <React.StrictMode>
    <ConverterTool />
  </React.StrictMode>
);