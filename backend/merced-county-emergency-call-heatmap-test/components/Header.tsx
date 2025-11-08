
import React from 'react';

export const Header: React.FC = () => {
  return (
    <header className="bg-gray-800/50 backdrop-blur-sm shadow-lg p-3 text-center z-10 border-b border-gray-700">
      <h1 className="text-xl md:text-2xl font-bold text-white tracking-tight">
        Merced County
      </h1>
      <p className="text-sm text-gray-400">Emergency Call Heatmap</p>
    </header>
  );
};
