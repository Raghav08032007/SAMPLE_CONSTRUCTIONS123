import React, { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';

interface CardImageCarouselProps {
  images: string[];
  alt: string;
  interval?: number; // Auto-play interval in ms (default 4000)
}

const SLICE_COUNT = 6;

export default function CardImageCarousel({ images, alt, interval = 4000 }: CardImageCarouselProps) {
  const [currentIndex, setCurrentIndex] = useState(0);
  const [isHovered, setIsHovered] = useState(false);

  const validImages = images && images.length > 0 
    ? images 
    : ['https://images.unsplash.com/photo-1600585154340-be6161a56a0c?auto=format&fit=crop&w=800&q=80'];

  useEffect(() => {
    if (validImages.length <= 1 || isHovered) return;

    const timer = setInterval(() => {
      setCurrentIndex((prev) => (prev + 1) % validImages.length);
    }, interval);

    return () => clearInterval(timer);
  }, [validImages.length, isHovered, interval]);

  if (validImages.length <= 1) {
    return (
      <img 
        src={validImages[0]} 
        alt={alt} 
        className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-700" 
      />
    );
  }

  // Generate an array of slice indices
  const slices = Array.from({ length: SLICE_COUNT }, (_, i) => i);

  return (
    <div 
      className="w-full h-full relative perspective-1000 overflow-hidden"
      onMouseEnter={() => setIsHovered(true)}
      onMouseLeave={() => setIsHovered(false)}
    >
      <AnimatePresence initial={false}>
        <motion.div
          key={currentIndex}
          className="absolute inset-0 w-full h-full"
        >
          {slices.map((i) => (
            <motion.div
              key={i}
              className="absolute top-0 bottom-0 overflow-hidden preserve-3d bg-neutral-concrete"
              style={{
                left: `${i * (100 / SLICE_COUNT)}%`,
                width: `${100 / SLICE_COUNT}%`,
                transformOrigin: 'left',
              }}
              initial={{ rotateY: 90, opacity: 0 }}
              animate={{ rotateY: 0, opacity: 1 }}
              exit={{ rotateY: -90, opacity: 0 }}
              transition={{
                duration: 0.6,
                ease: 'easeInOut',
                delay: i * 0.08, // Stagger effect from left to right
              }}
            >
              <img
                src={validImages[currentIndex]}
                alt={`${alt} - view ${currentIndex + 1}`}
                className="absolute top-0 h-full max-w-none object-cover"
                style={{
                  left: `-${i * 100}%`,
                  width: `${SLICE_COUNT * 100}%`,
                }}
              />
            </motion.div>
          ))}
        </motion.div>
      </AnimatePresence>

      {/* Navigation Indicators */}
      <div className="absolute bottom-2 left-0 right-0 flex justify-center space-x-1.5 z-20">
        {validImages.map((_, idx) => (
          <div
            key={idx}
            className={`w-1.5 h-1.5 rounded-full transition-all duration-300 shadow-sm ${
              idx === currentIndex ? 'bg-white scale-125' : 'bg-white/50'
            }`}
          />
        ))}
      </div>
    </div>
  );
}
