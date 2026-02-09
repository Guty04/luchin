import { z } from "zod";

export const networkServiceSchema = z.object({
  port: z.number(),
  protocol: z.string(),
});

export type NetworkService = z.infer<typeof networkServiceSchema>;
