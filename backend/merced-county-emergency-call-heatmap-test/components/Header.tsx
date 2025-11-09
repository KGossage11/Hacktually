export const Header = () => {
  return (
    <header className="bg-gray-800 p-4 shadow-lg">
      <div className="flex items-center justify-between max-w-7xl mx-auto">
        <div>
          <h1 className="text-2xl font-bold text-indigo-400">
            Merced EMS Emergency Call Heatmap
          </h1>
          <p className="text-gray-400 text-sm">
            Real-time visualization of emergency call distribution
          </p>
        </div>
        <a 
          href="/" 
          className="px-4 py-2 bg-indigo-600 hover:bg-indigo-700 rounded-lg text-white font-semibold transition"
        >
          ← Back to Optimizer
        </a>
      </div>
    </header>
  );
};