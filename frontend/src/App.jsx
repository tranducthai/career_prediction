import React, { Fragment } from "react";
import { useSelector } from "react-redux";
import GlobalDispatch from "./store/dispatch/globaDispatch.jsx";
import System from "./routes/System";

const App = () => {
  let isLoggedIn = useSelector((state) => state.user.isLoggedIn);
  return (
    <Fragment>
      <GlobalDispatch />
      <div className="main-container">
        <span className="content-container">
          <System />
        </span>
      </div>
    </Fragment>
  );
};

export default App;
