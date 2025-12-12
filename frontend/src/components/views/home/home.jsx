import React, { useEffect, useState, useRef } from "react";
import { useSelector } from "react-redux";
import { FormattedMessage } from "react-intl";
import axios from "axios";

import api from "../../../axios.js";

import "./home.scss";
import en from "../../../translations/en.json";
import surveyQuestion from "../../../utils/survey.json";

export default function Home() {
  let language = useSelector((state) => state.app.language);
  const [responses, setResponses] = useState({});
  let survey = surveyQuestion[language];

  const handleSelect = (questionId, score) => {
    setResponses((prev) => ({
      ...prev,
      [questionId]: score,
    }));
  };
  const calculateScore = () => {
    const result = survey.map((category) => {
      const total = category.questions.reduce((sum, q) => {
        const score = responses[q.id] || 1; // default 1 point if unanswered
        return sum + score;
      }, 0);

      return {
        category: category.category,
        total,
      };
    });

    return result;
  };

  const getSuggestedJob = () => {
    const controller = new AbortController();
    const fetchMovies = async () => {
      try {
        const res = await api.post(`http://localhost:8000/api/v1/predict`, {
          
id: calculateScore().map(c => c.total)         
        });

        alert(res);
        console.log(res);
      } catch (err) {
        if (axios.isCancel(err)) return; // bỏ qua
        console.error("error: ", err.message);
      }
    };

    fetchMovies();

    return () => {
      if (controller) controller.abort();
    };
  };

  return (
    <div className="home">
      <div className="survey-container">
        <h1 className="survay-name">Khảo sát năng lực</h1>
        {survey.map((category) => (
          <div key={category.category} className="question-block">
            <h3 className="category">{category.category}</h3>
            {category.questions.map((q) => (
              <div key={q.id}>
                <p className="question">
                  {q.id}. {q.text}
                </p>
                {q.options.map((o, i) => (
                  <label key={i}>
                    <input
                      type="radio"
                      name={`q${q.id}`}
                      value={i + 1}
                      onChange={() => handleSelect(q.id, i + 1)}
                    />
                    {o}
                  </label>
                ))}
              </div>
            ))}
          </div>
        ))}
        <button onClick={getSuggestedJob} className="button-submit">
          Tính điểm
        </button>
      </div>
    </div>
  );
}
