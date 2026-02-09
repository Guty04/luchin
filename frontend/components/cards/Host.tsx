// UI components & constants
import { SHODAN_URL } from "@/constants";
import {
  getServiceColor,
  getServiceIcon,
  getTechColor,
  getTechIcon,
} from "@/utils";
import {
  AlertCircle,
  Check,
  Copy,
  Globe,
  Mail,
  Monitor,
  Network,
  Package,
  Search,
  Server,
  ShieldAlert,
} from "lucide-react";

// Types
import { Host as HostType } from "@/schemas";

// Hooks
import { useState } from "react";

type HostOptions = HostType & {
  wazuh_option: boolean;
  censys_option: boolean;
  technologies_option: boolean;
};

export default function Host({
  alias,
  dependency,
  hostname,
  ip_address,
  network_services,
  technologies,
  wazuh_agent,
  wazuh_option,
  censys_option,
  technologies_option,
}: HostOptions) {
  const [copiedField, setCopiedField] = useState<string | null>(null);

  const copyToClipboard = (text: string, field: string) => {
    navigator.clipboard.writeText(text);
    setCopiedField(`${field}-${text}`);
    setTimeout(() => setCopiedField(null), 2000);
  };

  const onClickService = (port: number) => {
    window.open(
      `http://${ip_address}:${port}`,
      "_blank",
      "noopener,noreferrer"
    );
  };

  return (
    <div className="bg-white rounded-xl h-full flex flex-col p-4 sm:p-6">
      {/* Header - Fixed height */}
      <div className="border-b border-gray-200 flex-shrink-0">
        <div className="flex flex-col sm:flex-row sm:items-start sm:justify-between gap-4">
          <div className="flex-1 min-w-0">
            <div className="flex items-center gap-3 mb-2">
              <Server className="h-5 w-5 text-blue-500 flex-shrink-0" />
              <div className="flex items-center gap-2 min-w-0 flex-1">
                <h3 className="text-lg font-semibold text-gray-900 font-mono truncate">
                  {ip_address}
                </h3>
                <button
                  onClick={() => copyToClipboard(ip_address, "ip")}
                  className="p-1 hover:bg-gray-100 rounded transition-colors flex-shrink-0"
                  title="Copy IP address"
                >
                  {copiedField === `ip-${ip_address}` ? (
                    <Check className="h-4 w-4 text-emerald-600" />
                  ) : (
                    <Copy className="h-4 w-4 text-gray-400" />
                  )}
                </button>
              </div>
            </div>
            <div className="flex items-center">
              <p className="text-sm text-gray-600 font-mono break-all">
                {hostname} {alias && `- ${alias}`}
              </p>
            </div>
          </div>
          {wazuh_agent && wazuh_option && (
            <div className="flex-shrink-0 self-start">
              <div className="flex items-center gap-2">
                <div className="h-2 w-2 bg-emerald-500 rounded-full animate-pulse flex-shrink-0" />
                <span className="text-sm font-medium text-emerald-700">
                  Wazuh Agent Active
                </span>
              </div>
            </div>
          )}
        </div>
      </div>

      {/* Content - Flexible height with consistent sections */}
      <div className="pt-2 flex-1 flex flex-col">
        {/* Dependency Info - Always present */}
        <div className="space-y-2 mb-4">
          <div className="flex items-center gap-2">
            <Network
              className={`h-4 w-4 ${dependency.color.trim()} flex-shrink-0`}
            />
            <span className="text-sm font-medium text-gray-900 truncate">
              {dependency.name}
            </span>
          </div>
          <div className="pl-6">
            <span className="inline-flex items-center px-2 py-1 text-xs font-mono text-gray-500 bg-gray-100 rounded break-all">
              {dependency.network}
            </span>
          </div>
        </div>

        {/* Owners - Always present */}
        <div className="space-y-2 mb-4">
          <div className="flex items-center gap-2">
            <Mail className="h-4 w-4 text-yellow-500 flex-shrink-0" />
            <span className="text-sm font-medium text-gray-900">Emails</span>
          </div>
          <div className="flex flex-wrap gap-2 pl-6">
            {dependency.owners.map((owner, ownerIndex) => (
              <span
                key={ownerIndex}
                className="inline-flex items-center gap-1 bg-gray-100 rounded px-2 py-1 text-xs text-gray-700 break-all max-w-full"
              >
                <span className="truncate">{owner}</span>
                <button
                  onClick={() => copyToClipboard(owner, "email")}
                  className="p-1 hover:bg-gray-200 rounded transition-colors flex-shrink-0"
                  title="Copy email address"
                >
                  {copiedField === `email-${owner}` ? (
                    <Check className="h-3 w-3 text-emerald-600" />
                  ) : (
                    <Copy className="h-3 w-3 text-gray-400" />
                  )}
                </button>
              </span>
            ))}
          </div>
        </div>

        <div className="space-y-3 mb-6">
          <div className="flex items-center gap-2">
            <Globe className="h-4 w-4 text-blue-500 flex-shrink-0" />
            <span className="text-sm font-medium text-gray-900">
              Exposed Services
            </span>
            {network_services && network_services.length > 0 && (
              <a
                target="_blank"
                rel="noopener noreferrer"
                href={`${SHODAN_URL}${ip_address}`}
                className="text-xs text-gray-500 bg-gray-100 px-2 py-1 rounded self-ending hover:bg-gray-200 transition-colors ml-auto"
              >
                View details
              </a>
            )}
          </div>
          {/* Network Services Info - Standardized height section */}
          {network_services && network_services.length > 0 ? (
            <div className="pl-6">
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                {network_services.map((service, index) => {
                  const Icon = getServiceIcon(service.protocol);

                  return (
                    <div
                      key={index}
                      onClick={() => onClickService(service.port)}
                      className={`cursor-pointer flex items-center gap-2 px-3 py-2 rounded-lg text-xs font-medium ${getServiceColor(
                        service.protocol
                      )}`}
                    >
                      <Icon size={14} className="flex-shrink-0" />
                      <span className="font-mono">{service.port}</span>
                      <span className="ml-auto font-semibold">
                        {service.protocol}
                      </span>
                    </div>
                  );
                })}
              </div>
            </div>
          ) : (
            <div className="flex flex-col items-center justify-center h-[130px] xl:h-[90px] w-full text-center bg-gray-100 rounded-lg">
              <div className="flex items-center justify-center gap-2 text-gray-500">
                <Search size={16} className="flex-shrink-0" />
                <span className="text-sm font-medium">
                  {censys_option
                    ? "No services detected"
                    : "No option selected"}
                </span>
              </div>
              <p className="text-xs text-gray-500">
                {censys_option ? "This host is not exposing any services" : ""}
              </p>
            </div>
          )}
        </div>
        <div className="space-y-3 mb-6">
          <div className="flex items-center gap-2">
            <Package className="h-4 w-4 text-orange-500 flex-shrink-0" />
            <span className="text-sm font-medium text-gray-900">
              Installed Software
            </span>
          </div>

          {technologies && technologies.length > 0 ? (
            <div className="pl-6">
              <div className="space-y-2">
                {technologies.map((app, index) => {
                  const Icon = getTechIcon(app.name);

                  return (
                    <div
                      key={index}
                      className={`flex items-center justify-between gap-3 px-3 py-2 rounded-lg transition-colors ${getTechColor(
                        app.name
                      )}`}
                    >
                      <div className="flex items-center gap-2 min-w-0 flex-1">
                        <Icon size={16} className="flex-shrink-0" />
                        <span className="text-sm font-medium text-gray-900 truncate">
                          {app.name}
                        </span>
                      </div>
                      {app.version ? (
                        <span className="text-xs font-mono font-semibold px-2 py-1 rounded flex-shrink-0">
                          v{app.version}
                        </span>
                      ) : (
                        <span className="text-xs text-gray-400 italic flex-shrink-0">
                          No version
                        </span>
                      )}
                    </div>
                  );
                })}
              </div>
            </div>
          ) : (
            <div className="flex flex-col items-center justify-center h-[130px] xl:h-[90px] w-full text-center bg-gray-100 rounded-lg">
              <div className="flex items-center justify-center gap-2 text-gray-500">
                <ShieldAlert size={16} className="flex-shrink-0" />
                <span className="text-sm font-medium">
                  {technologies_option
                    ? "No Pacckages detected"
                    : "No option selected"}
                </span>
              </div>
              <p className="text-xs text-gray-500">
                {technologies_option ? "This host not have any package" : ""}
              </p>
            </div>
          )}
        </div>
        {/* Wazuh Agent Info - Standardized height section */}
        <div className="flex-1 min-h-[100px]">
          <div className="flex items-center gap-2 mb-3">
            <Monitor className="h-4 w-4 text-purple-500 flex-shrink-0" />
            <span className="text-sm font-medium text-gray-900">
              Monitoring Status
            </span>
          </div>

          {wazuh_agent ? (
            <div className="pl-6">
              {/* Agent Details - Always show this section */}
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 text-sm">
                <div className="min-w-0">
                  <span className="text-gray-500">Agent ID:</span>
                  <span className="ml-2 text-gray-900 font-mono break-all">
                    {wazuh_agent.id}
                  </span>
                </div>
                <div className="min-w-0">
                  <span className="text-gray-500">Agent Name:</span>
                  <span className="ml-2 text-gray-900 font-mono break-all">
                    {wazuh_agent.name}
                  </span>
                </div>
                <div className="min-w-0">
                  <span className="text-gray-500">Operative System:</span>
                  <span className="ml-2 text-gray-900 font-mono break-all">
                    {wazuh_agent.os.name}
                  </span>
                </div>
                <div className="min-w-0">
                  <span className="text-gray-500">Version:</span>
                  <span className="ml-2 text-gray-900 font-mono break-all">
                    {wazuh_agent.os.version}
                  </span>
                </div>
                <div className="min-w-0 flex items-center gap-2">
                  <span className="text-gray-500">Groups:</span>
                  {wazuh_agent.group && wazuh_agent.group.length > 0 ? (
                    <div className="flex gap-1 flex-wrap">
                      {wazuh_agent.group.map((group, groupIndex) => (
                        <span
                          key={groupIndex}
                          className="inline-flex items-center px-2 py-1 text-xs text-purple-800 bg-purple-100 rounded break-all"
                        >
                          {group}
                        </span>
                      ))}
                    </div>
                  ) : (
                    <span className="text-xs text-gray-400 italic">
                      No groups assigned
                    </span>
                  )}
                </div>
              </div>
            </div>
          ) : (
            <div className="flex flex-col items-center justify-center h-[130px] xl:h-[90px] w-full text-center bg-red-50 rounded-lg">
              <div className="flex items-center justify-center gap-2 text-red-600">
                <AlertCircle size={16} className="flex-shrink-0" />
                <span className="text-sm font-medium">
                  {wazuh_option
                    ? "No Wazuh Agent Detected"
                    : "No option selected"}
                </span>
              </div>
              <p className="text-xs text-red-500">
                {wazuh_option
                  ? "This host is not being monitored by Wazuh"
                  : ""}
              </p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
