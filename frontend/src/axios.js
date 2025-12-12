import axios from "axios";
import _ from "lodash";
import { token_expired } from "./containers/auth/authContainer.js";

import config from "./config";

const instance = axios.create({
  baseURL: import.meta.env.VITE_BACKEND_URL,
  withCredentials: true,
});

const createError = (
  httpStatusCode,
  statusCode,
  errorMessage,
  problems,
  errorCode = ""
) => {
  const error = new Error();
  error.httpStatusCode = httpStatusCode;
  error.statusCode = statusCode;
  error.errorMessage = errorMessage;
  error.problems = problems;
  error.errorCode = errorCode + "";
  return error;
};

export const isSuccessStatusCode = (s) => {
  const statusType = typeof s;
  return (
    (statusType === "number" && s === 200) ||
    (statusType === "string" && s.toUpperCase() === "OK")
  );
};

instance.interceptors.request.use((config) => {
  const token = localStorage.getItem("accessToken");
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});
instance.interceptors.response.use(
  (response) => {
    // Thrown error for request with OK status code
    const { data } = response;
    console.log(data);

    // Return direct data to callback
    if (data.hasOwnProperty("status") && data.hasOwnProperty("data")) {
      return data["data"];
    }
    // Handle special case
    if (data.hasOwnProperty("status") && _.keys(data).length === 1) {
      return null;
    }
    return response.data;
  },
  (error) => {
    const { response } = error;
    if (response == null) {
      return Promise.reject(error);
    }

    const { data } = response;
    if (data.hasOwnProperty("status") && !isSuccessStatusCode(data["status"])) {
      if (data.hasOwnProperty("errCode") && data["errCode"] == "login") {
        console.log("need to login again");
        token_expired();
      }
      return Promise.reject(
        createError(
          response.status, //http status
          data["status"],
          data["message"],
          null,
          data["errcode"] ? data["errcode"] : ""
        )
      );
    }

    if (data.hasOwnProperty("status") && data.hasOwnProperty("message")) {
      return Promise.reject(
        createError(response.status, data["status"], data["message"])
      );
    }

    return Promise.reject(createError(response.status));
  }
);

export default instance;
