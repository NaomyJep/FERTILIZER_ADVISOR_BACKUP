import { api } from "./api";

export interface ApiFeedbackInput {
  rating: number;
  feedback?: string;
  email?: string;
}

export const feedbackService = {
  submitFeedback: (data: ApiFeedbackInput) =>
    api.post<{ message: string }>("/feedback/", data),
};
