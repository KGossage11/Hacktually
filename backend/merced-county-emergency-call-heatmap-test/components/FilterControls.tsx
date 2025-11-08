
import React from 'react';
import type { CallType, CallTypeInfo } from '../types';

interface FilterControlsProps {
  callTypes: CallTypeInfo[];
  activeFilter: CallType | 'ALL';
  setActiveFilter: (filter: CallType | 'ALL') => void;
}

const FilterButton: React.FC<{
    label: string;
    bgColor: string;
    isActive: boolean;
    onClick: () => void;
}> = ({ label, bgColor, isActive, onClick }) => {
    const activeClasses = 'ring-2 ring-offset-2 ring-offset-gray-800 ring-white scale-105';
    const inactiveClasses = 'hover:bg-opacity-80';

    return (
        <button
            onClick={onClick}
            className={`px-4 py-2 text-sm font-semibold text-white rounded-full shadow-md transition-all duration-200 focus:outline-none ${bgColor} ${isActive ? activeClasses : inactiveClasses}`}
        >
            {label}
        </button>
    );
}

export const FilterControls: React.FC<FilterControlsProps> = ({ callTypes, activeFilter, setActiveFilter }) => {
  return (
    <div className="bg-gray-800/60 backdrop-blur-md p-2 rounded-full shadow-lg flex items-center justify-center space-x-2">
      <FilterButton 
        label="All"
        bgColor="bg-gray-600"
        isActive={activeFilter === 'ALL'}
        onClick={() => setActiveFilter('ALL')}
      />
      {callTypes.map(({ type, label, color }) => (
        <FilterButton
          key={type}
          label={label}
          bgColor={color}
          isActive={activeFilter === type}
          onClick={() => setActiveFilter(type)}
        />
      ))}
    </div>
  );
};
