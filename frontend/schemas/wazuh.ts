import { z } from "zod";
import { osSchema } from "./os";

export const wazuhSchema = z.object({
  id: z.string(),
  name: z.string(),
  group: z.array(z.string()),
  os: osSchema,
});

export type Wazuh = z.infer<typeof wazuhSchema>;
