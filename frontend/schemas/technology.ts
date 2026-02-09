import { z } from "zod";

export const technologySchema = z.object({
  name: z.string(),
  version: z.string(),
});

export type Technology = z.infer<typeof technologySchema>;
