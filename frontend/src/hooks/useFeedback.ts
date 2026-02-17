export const feedbackKeys = {
  all: ["feedback"] as const,
  submit: () => [...feedbackKeys.all, "submit"] as const,
};
