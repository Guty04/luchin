import { z } from "zod";
import { dependencySchema } from "./dependency";
import { networkServiceSchema } from "./network_service";
import { technologySchema } from "./technology";
import { wazuhSchema } from "./wazuh";

export const hostSchema = z.object({
  ip_address: z.ipv4(),
  hostname: z.string().optional(),
  alias: z.string().optional(),
  dependency: dependencySchema,
  wazuh_agent: z.optional(wazuhSchema),
  network_services: z.optional(z.array(networkServiceSchema)),
  technologies: z.optional(z.array(technologySchema)),
});

export type Host = z.infer<typeof hostSchema>;
