import React, { useState, useEffect } from 'react';
import { Home, User, Code, Github, Linkedin, Sun, Moon } from 'lucide-react';
import { Button } from './ui/button';
import ChatWidget from './ChatWidget';

const HomePage = () => {
  const [currentTime, setCurrentTime] = useState('');
  const [isDarkMode, setIsDarkMode] = useState(false);
  const [showChat, setShowChat] = useState(false);
  const [profileData, setProfileData] = useState(null);

  useEffect(() => {
    const updateTime = () => {
      const now = new Date();
      const timeString = now.toLocaleTimeString('en-GB', {
        hour12: false,
        hour: '2-digit',
        minute: '2-digit',
        second: '2-digit'
      });
      setCurrentTime(timeString);
    };

    updateTime();
    const interval = setInterval(updateTime, 1000);

    // Load profile data
    const loadProfile = async () => {
      try {
        const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
        const response = await fetch(`${BACKEND_URL}/api/profile/`);
        if (response.ok) {
          const data = await response.json();
          setProfileData(data);
        }
      } catch (error) {
        console.error('Error loading profile:', error);
      }
    };

    // Track page visit
    const trackVisit = async () => {
      try {
        const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
        await fetch(`${BACKEND_URL}/api/analytics/visit`, {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify({ page: 'home' })
        });
      } catch (error) {
        console.error('Error tracking visit:', error);
      }
    };

    loadProfile();
    trackVisit();

    return () => clearInterval(interval);
  }, []);

  const toggleTheme = () => {
    setIsDarkMode(!isDarkMode);
    document.documentElement.classList.toggle('dark');
  };

  const navigationItems = [
    { icon: Home, href: '/', label: 'Home' },
    { icon: User, href: '/about', label: 'About' },
    { icon: Code, href: '/projects', label: 'Projects' },
    { icon: Github, href: 'https://github.com/ifalfahri', label: 'GitHub', external: true },
    { icon: Linkedin, href: 'https://www.linkedin.com/in/ifalfahri/', label: 'LinkedIn', external: true },
  ];

  return (
    <div className={`min-h-screen transition-colors duration-300 ${
      isDarkMode ? 'bg-zinc-900 text-white' : 'bg-gradient-to-br from-purple-50 to-pink-50 text-black'
    }`}>
      {/* Header */}
      <header className="flex justify-between items-center p-6 md:p-8">
        <div className="flex items-center space-x-2">
          <div className="w-8 h-8">
            <svg viewBox="0 0 24 24" className="w-full h-full fill-current">
              <path d="M12 2L2 7L12 12L22 7L12 2Z" />
              <path d="M2 17L12 22L22 17" />
              <path d="M2 12L12 17L22 12" />
            </svg>
          </div>
        </div>
        <div className="text-sm font-mono">
          {currentTime}
        </div>
      </header>

      {/* Main Content */}
      <main className="flex flex-col items-center justify-center min-h-[80vh] px-6 md:px-8">
        {/* Logo and Name */}
        <div className="text-center mb-16">
          <div className="w-16 h-16 mx-auto mb-4">
            <svg viewBox="0 0 48 48" className="w-full h-full fill-current">
              <path d="M24 4L8 14L24 24L40 14L24 4Z" />
              <path d="M8 34L24 44L40 34" />
              <path d="M8 24L24 34L40 24" />
            </svg>
          </div>
          <h1 className="text-sm tracking-[0.2em] font-light">
            IFAL FAHRI A
          </h1>
        </div>

        {/* Main Typography */}
        <div className="text-center mb-16 max-w-6xl">
          <h2 className="text-4xl md:text-6xl lg:text-8xl font-black leading-tight mb-8">
            <span className="block">FRONTEND DEVELOPER</span>
            <span className="block">BACKEND DEVELOPER</span>
            <span className="block">DESIGN DREAMER</span>
          </h2>
        </div>

        {/* Description */}
        <div className="text-center max-w-3xl mb-16 px-4">
          <p className="text-base md:text-lg leading-relaxed opacity-70">
            {profileData ? profileData.description : 
             "Hi, I'm Ifal Fahri A, A designer and developer studying Intermediate Engineering. Mainly focused on Web Development and UI/UX Design. I love creating intuitive and visually appealing stuff like this."
            }
          </p>
        </div>

        {/* Scroll Indicator */}
        <div className="animate-bounce">
          <div className="w-6 h-10 border-2 border-current rounded-full flex justify-center">
            <div className="w-1 h-3 bg-current rounded-full mt-2 animate-pulse"></div>
          </div>
        </div>
      </main>

      {/* Bottom Navigation */}
      <nav className="fixed bottom-8 left-1/2 transform -translate-x-1/2">
        <div className={`flex items-center space-x-6 px-6 py-3 rounded-full backdrop-blur-md ${
          isDarkMode ? 'bg-black/20 border border-white/10' : 'bg-white/20 border border-black/10'
        }`}>
          {navigationItems.map((item, index) => {
            const Icon = item.icon;
            return (
              <Button
                key={index}
                variant="ghost"
                size="sm"
                className="w-10 h-10 p-0 rounded-full hover:scale-110 transition-transform"
                onClick={() => {
                  if (item.external) {
                    window.open(item.href, '_blank');
                  } else {
                    // Handle internal navigation
                    console.log(`Navigate to ${item.href}`);
                  }
                }}
              >
                <Icon size={18} />
              </Button>
            );
          })}
          <Button
            variant="ghost"
            size="sm"
            className="w-10 h-10 p-0 rounded-full hover:scale-110 transition-transform"
            onClick={toggleTheme}
          >
            {isDarkMode ? <Sun size={18} /> : <Moon size={18} />}
          </Button>
        </div>
      </nav>

      {/* Chat Widget Trigger */}
      <div className="fixed bottom-8 right-8 z-50">
        <Button
          onClick={() => setShowChat(true)}
          className="bg-black text-white hover:bg-gray-800 rounded-full px-4 py-2 text-sm shadow-lg hover:scale-105 transition-transform relative"
          style={{ zIndex: 9999 }}
        >
          Need help? Chat with IfalAI!
        </Button>
      </div>

      {/* Chat Widget */}
      {showChat && (
        <ChatWidget 
          isOpen={showChat} 
          onClose={() => setShowChat(false)} 
        />
      )}
    </div>
  );
};

export default HomePage;