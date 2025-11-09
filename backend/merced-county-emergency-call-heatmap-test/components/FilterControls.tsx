import { CallType, CallTypeInfo } from '../types';

interface FilterControlsProps {
  callTypes: CallTypeInfo[];
  activeFilter: CallType | 'ALL';
  setActiveFilter: (filter: CallType | 'ALL') => void;
}

export const FilterControls = ({ callTypes, activeFilter, setActiveFilter }: FilterControlsProps) => {
  return (
    <div className="bg-gray-800 rounded-lg shadow-lg p-3 flex flex-wrap gap-2 justify-center">
      <button
        onClick={() => setActiveFilter('ALL')}
        className={`px-4 py-2 rounded-md font-semibold transition ${
          activeFilter === 'ALL'
            ? 'bg-indigo-600 text-white'
            : 'bg-gray-700 text-gray-300 hover:bg-gray-600'
        }`}
      >
        All Calls
      </button>
      {callTypes.map((callType) => (
        <button
          key={callType.type}
          onClick={() => setActiveFilter(callType.type)}
          className={`px-4 py-2 rounded-md font-semibold transition ${
            activeFilter === callType.type
              ? `${callType.color} text-white`
              : 'bg-gray-700 text-gray-300 hover:bg-gray-600'
          }`}
        >
          {callType.label} Priority
        </button>
      ))}
    </div>
  );
};