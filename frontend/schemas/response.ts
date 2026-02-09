import { z } from "zod";
import { hostSchema } from "./host";

export const responseSchema = z.object({
  hosts: z.array(hostSchema),
  hosts_queried: z.int(),
  hosts_founded: z.int(),
});

export const errorResponseSchema = z.object({
  detail: z.string(),
});

export type ResponseSchema = z.infer<typeof responseSchema>;
export type ErrorResponse = z.infer<typeof errorResponseSchema>;
