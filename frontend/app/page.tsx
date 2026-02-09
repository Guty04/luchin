"use client";

// UI components and constants
import { Host, InputQuery } from "@/components";
import { AlertCircle } from "lucide-react";

// Hooks
import { useHostInformation } from "@/hooks";
import { useState } from "react";

export default function Home() {
  const [searchQuery, setSearchQuery] = useState<string>("");
  const [wazuhInformation, setWazuhInformation] = useState<boolean>(false);
  const [censysInformation, setCensysInformation] = useState<boolean>(false);
  const [technologiesInformation, setTechnologiesInformation] =
    useState<boolean>(false);
  const { data, isLoading, isError, error, mutate } = useHostInformation();

  const clearStates = () => {
    setSearchQuery("");
    setWazuhInformation(false);
    setCensysInformation(false);
    setTechnologiesInformation(false);
  };

  const handleClick = () => {
    mutate({
      hostQueried: searchQuery,
      getWazuhInformation: wazuhInformation,
      getCensysInformation: censysInformation,
      getTechnologiesInformation: technologiesInformation,
    });
    clearStates();
  };

  const onClickMap = () => {
    console.log("View in map clicked");
  };

  return (
    <div>
      <div className="mb-6">
        <h1 className="text-2xl font-bold text-gray-900 mb-2">GUIKI</h1>
        <p className="text-gray-600">
          Toda la sabiduría de la antigua Wiki... ahora con más Guty.
        </p>
      </div>

      <div className="mb-6">
        <InputQuery
          isDisabled={isLoading}
          handleSearch={handleClick}
          clearStates={clearStates}
          placeholder="Search hosts by IP address or hostname"
          searchQuery={searchQuery}
          setSearchQuery={setSearchQuery}
          wazuhInformation={wazuhInformation}
          setWazuhInformation={setWazuhInformation}
          censysInformation={censysInformation}
          setCensysInformation={setCensysInformation}
          technologiesInformation={technologiesInformation}
          setTechnologiesInformation={setTechnologiesInformation}
        />
        {!isError && !isLoading && data && (
          <div className="flex mt-3 justify-between">
            <p className="text-sm text-gray-500">
              {data.hosts_founded} of {data.hosts_queried} hosts founded
            </p>
            <span
              onClick={onClickMap}
              className="text-sm text-blue-500 underline cursor-pointer"
            >
              View in map
            </span>
          </div>
        )}
      </div>

      {isError && (
        <div className="relative rounded-lg p-4 mb-4 bg-red-50  text-red-800 animate-in fade-in-0 slide-in-from-top-1 duration-300">
          <div className="flex items-start gap-3">
            <AlertCircle className="h-5 w-5 mt-0.5 flex-shrink-0 text-red-500" />

            <div className="flex-1 min-w-0">
              <h3 className="font-semibold text-sm mb-1">Error</h3>
              <p className="text-sm leading-relaxed">{error?.message}</p>
            </div>
          </div>
        </div>
      )}

      {!isError && data && data.hosts.length === 0 ? (
        <div className="text-center py-12">
          <div className="text-gray-400 mb-4">
            <svg
              className="mx-auto h-12 w-12"
              fill="none"
              viewBox="0 0 24 24"
              stroke="currentColor"
            >
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth={1}
                d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"
              />
            </svg>
          </div>
          <h3 className="text-lg font-medium text-gray-900 mb-2">
            No hosts founded
          </h3>
          <p className="text-gray-500 text-sm">
            Try adjusting your search criteria or check back later.
          </p>
        </div>
      ) : (
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 sm:gap-6">
          {!isError &&
            data &&
            data.hosts.map((host, index) => (
              <div className="min-h-[400px]" key={index}>
                <Host
                  {...host}
                  wazuh_option={wazuhInformation}
                  technologies_option={technologiesInformation}
                  censys_option={censysInformation}
                />
              </div>
            ))}
        </div>
      )}
    </div>
  );
}
