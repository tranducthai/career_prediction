from backend.models.score import Score
from backend.models.career_predict import  CareerPredictor

class GetJobPredictService:

    def get_job_predict(self, input_score: Score) -> str:
        print(f"Received Score with id: {input_score.id}")
        predictor = CareerPredictor()
        suggestions = predictor.predict(input_score.id, threshold=1)
        result_text = "---  KẾT QUẢ GỢI Ý ---\n"

        for i, item in enumerate(suggestions):
            result_text += f"{i+1}. {item['career']} (Độ phù hợp: {item['display_score']}%)\n"
        print(result_text)
        return result_text
get_job_predict_service = GetJobPredictService()
