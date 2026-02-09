import { z } from "zod";

export const dependencySchema = z.object({
  name: z.string().min(1).max(255),
  color: z.string(),
  network: z.string().min(1).max(50),
  owners: z.array(z.email()),
});

export type Dependency = z.infer<typeof dependencySchema>;
