import { ResponseSchema } from "@/schemas";
import { getHostInformation } from "@/service/hostInformation";
import { useMutation } from "react-query";

interface ErrorResponse {
  message: string;
}

interface OptionsQueried {
  hostQueried: string;
  getWazuhInformation: boolean;
  getCensysInformation: boolean;
  getTechnologiesInformation: boolean;
}

export function useHostInformation() {
  return useMutation<ResponseSchema, ErrorResponse, OptionsQueried>({
    mutationKey: [
      "hosts",
      "wazuh_information",
      "censys_information",
      "technologies_information",
    ],
    mutationFn: async (options: OptionsQueried): Promise<ResponseSchema> =>
      getHostInformation(
        options.hostQueried,
        options.getWazuhInformation,
        options.getCensysInformation,
        options.getTechnologiesInformation
      ),
  });
}
