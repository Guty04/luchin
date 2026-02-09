import { z } from "zod";

export const osSchema = z.object({
  arch: z.string(),
  codename: z.string(),
  name: z.string(),
  version: z.string(),
});

export type OS = z.infer<typeof osSchema>;
