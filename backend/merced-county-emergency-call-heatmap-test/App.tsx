import React, { useState, useEffect, useMemo } from 'react';
import { Header } from './components/Header';
import { MapComponent } from './components/Map';
import { FilterControls } from './components/FilterControls';
import { EmergencyCall, CallType } from './types';
import { CALL_TYPES_INFO } from './constants';
import { LoadingSpinner } from './components/LoadingSpinner';

const App: React.FC = () => {
  const [allCalls, setAllCalls] = useState<EmergencyCall[]>([]);
  const [activeFilter, setActiveFilter] = useState<CallType | 'ALL'>('ALL');
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    // Fetch data from Flask API
    fetch('/api/calls')
      .then(res => res.json())
      .then(data => {
        setAllCalls(data);
        setIsLoading(false);
      })
      .catch(err => {
        console.error('Error fetching calls:', err);
        setIsLoading(false);
      });
  }, []);

  const filteredCalls = useMemo(() => {
    if (activeFilter === 'ALL') {
      return allCalls;
    }
    return allCalls.filter(call => call.type === activeFilter);
  }, [allCalls, activeFilter]);

  return (
    <div className="flex flex-col h-screen bg-gray-900 text-white font-sans">
      <Header />
      <main className="flex-grow flex flex-col md:flex-row relative">
        <div className="absolute top-4 left-1/2 -translate-x-1/2 md:left-4 md:translate-x-0 z-[1000] w-full md:w-auto px-4 md:px-0">
          <FilterControls
            callTypes={CALL_TYPES_INFO}
            activeFilter={activeFilter}
            setActiveFilter={setActiveFilter}
          />
        </div>
        <div className="flex-grow relative">
          {isLoading ? (
            <div className="absolute inset-0 flex items-center justify-center bg-gray-800 z-10">
              <LoadingSpinner />
            </div>
          ) : (
            <MapComponent data={filteredCalls} />
          )}
        </div>
      </main>
    </div>
  );
};

export default App;