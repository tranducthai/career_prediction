import actionTypes from "../actions/actionTypes";

const initialState = {
  started: true,
  language: "vi",
};

const appReducer = (state = initialState, action) => {
  switch (action.type) {
    case actionTypes.APP_CHANGE_TO_ENGLISH:
      return {
        ...state,
        language: "en",
      };
    case actionTypes.APP_CHANGE_TO_VIETNAMESE:
      return {
        ...state,
        language: "vi",
      };
    default:
      return state;
  }
};

export default appReducer;
