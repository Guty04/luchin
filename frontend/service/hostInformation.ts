import { apiClient } from "@/api/client";
import { ResponseSchema, responseSchema } from "@/schemas";

export async function getHostInformation(
  hosts: string,
  wazuh_information: boolean,
  censys_information: boolean,
  technologies_information: boolean
): Promise<ResponseSchema> {
  try {
    const response = await apiClient(
      `/network/internal_host/${hosts}?wazuh_information=${wazuh_information}&censys_information=${censys_information}&technologies_information=${technologies_information}`
    );
    return responseSchema.parse(response);
  } catch (error) {
    throw error;
  }
}
