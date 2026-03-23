import { createBrowserRouter } from "react-router";
import { LandingPage } from "./components/LandingPage";
import ConverterTool from "./components/ConverterTool";

export const router = createBrowserRouter([
  {
    path: "/",
    Component: LandingPage,
  },
  {
    path: "/converter",
    Component: ConverterTool,
  },
]);
