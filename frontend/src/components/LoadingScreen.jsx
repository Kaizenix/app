import React, { useState, useEffect } from 'react';

const LoadingScreen = () => {
  const [percentage, setPercentage] = useState(0);

  useEffect(() => {
    const interval = setInterval(() => {
      setPercentage(prev => {
        if (prev >= 100) {
          clearInterval(interval);
          return 100;
        }
        // Simulate realistic loading progression
        const increment = Math.random() * 15 + 5;
        return Math.min(prev + increment, 100);
      });
    }, 200);

    return () => clearInterval(interval);
  }, []);

  return (
    <div className="fixed inset-0 bg-zinc-900 flex flex-col items-center justify-center text-white z-50">
      <div className="text-sm tracking-wider mb-4 text-zinc-400">
        LOADING...
      </div>
      <div className="text-6xl md:text-8xl font-bold">
        {Math.round(percentage)}%
      </div>
    </div>
  );
};

export default LoadingScreen;