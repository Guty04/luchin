"use client";

import { ArrowRight, Loader2, Search, X } from "lucide-react";
import { useRef } from "react";

interface QueryProps {
  isDisabled: boolean;
  placeholder: string;
  searchQuery: string;
  wazuhInformation: boolean;
  censysInformation: boolean;
  technologiesInformation: boolean;
  handleSearch: () => void;
  clearStates: () => void;
  setSearchQuery: (query: string) => void;
  setWazuhInformation: (state: boolean) => void;
  setCensysInformation: (state: boolean) => void;
  setTechnologiesInformation: (state: boolean) => void;
}

export default function InputQuery({
  isDisabled,
  placeholder,
  searchQuery,
  wazuhInformation,
  censysInformation,
  technologiesInformation,
  handleSearch,
  clearStates,
  setSearchQuery,
  setWazuhInformation,
  setCensysInformation,
  setTechnologiesInformation,
}: QueryProps) {
  const inputRef = useRef<HTMLInputElement>(null);

  // Input changes
  const handleInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setSearchQuery(e.target.value);
  };

  // Input clear
  const handleClear = () => {
    clearStates();
    inputRef.current?.focus();
  };

  // Handle keys
  const handleKeyDown = (e: React.KeyboardEvent<HTMLInputElement>) => {
    if (e.key === "Enter" && searchQuery.trim() && !isDisabled) {
      handleSearch();
      handleClear();
    }
  };

  return (
    <div>
      <div className="relative flex items-center gap-2 w-full">
        {/* Input Container */}
        <div className="relative flex-1">
          <input
            disabled={isDisabled}
            ref={inputRef}
            type="text"
            placeholder={placeholder}
            className="w-full pl-10 py-3 rounded-xl bg-white text-gray-700 text-sm transition-all"
            value={searchQuery}
            onChange={handleInputChange}
            onKeyDown={handleKeyDown}
          />

          <Search
            size={18}
            className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400"
          />

          {/* Clear Button */}
          {searchQuery && !isDisabled && (
            <button
              onClick={handleClear}
              className="absolute right-3 top-1/2 transform -translate-y-1/2 text-gray-400 hover:text-gray-600 transition-colors"
            >
              <X size={16} />
            </button>
          )}
        </div>

        {/* Search Button */}
        <button
          onClick={handleSearch}
          disabled={!searchQuery.trim() || isDisabled}
          className="w-11 h-11 bg-blue-500 hover:bg-blue-600 disabled:bg-gray-300 disabled:cursor-not-allowed text-white rounded-xl flex items-center justify-center transition-colors shadow-sm"
          title="Buscar"
        >
          {isDisabled ? (
            <Loader2 size={20} className="animate-spin" />
          ) : (
            <ArrowRight size={20} />
          )}
        </button>
      </div>
      <div className="mt-3 px-1">
        <label className="text-gray-600 mt-3">Information required:</label>
      </div>
      <div className="flex-1 flex gap-4 px-1 py-1">
        <label className="flex items-center gap-2 cursor-pointer group">
          <input
            type="checkbox"
            checked={censysInformation}
            onChange={() => setCensysInformation(!censysInformation)}
            className="w-4 h-4 cursor-pointer"
          />
          <span className="text-sm text-gray-600 group-hover:text-gray-800 transition-colors">
            Services and ports
          </span>
        </label>
        <label className="flex items-center gap-2 cursor-pointer group">
          <input
            type="checkbox"
            checked={technologiesInformation}
            onChange={() =>
              setTechnologiesInformation(!technologiesInformation)
            }
            className="w-4 h-4 cursor-pointer"
          />
          <span className="text-sm text-gray-600 group-hover:text-gray-800 transition-colors">
            Technologies information
          </span>
        </label>
        <label className="flex items-center gap-2 cursor-pointer group">
          <input
            type="checkbox"
            checked={wazuhInformation}
            onChange={() => setWazuhInformation(!wazuhInformation)}
            className="w-4 h-4 cursor-pointer"
          />
          <span className="text-sm text-gray-600 group-hover:text-gray-800 transition-colors">
            Wazuh
          </span>
        </label>
      </div>
    </div>
  );
}
