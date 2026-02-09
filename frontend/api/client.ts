import { ErrorResponse, errorResponseSchema } from "@/schemas";

const BACKEND_URL: string = process.env.BACKEND_URL || "/api";

export async function apiClient(endpoint: string, options: RequestInit = {}) {
  const headers: HeadersInit = {
    ...((options.headers && "Content-Type" in options.headers) ||
    options.body instanceof FormData
      ? {}
      : { "Content-Type": "application/json" }),
  };

  const response: Response = await fetch(`${BACKEND_URL}${endpoint}`, {
    ...options,
    headers,
  });

  if (!response.ok) {
    const error: ErrorResponse = errorResponseSchema.parse(
      await response.json()
    );
    throw new Error(error.detail);
  }

  return await response.json();
}
