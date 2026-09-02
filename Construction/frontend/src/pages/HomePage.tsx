import React, { useEffect, useState, useRef } from 'react';
import { Link } from 'react-router-dom';
import { motion, AnimatePresence } from 'framer-motion';
import CardImageCarousel from '../components/motion/CardImageCarousel';
import HeroDissolveBanner from '../components/HeroDissolveBanner';
import { ScrollReveal, ScrollRevealGroup } from '../components/motion/ScrollReveal';
import { useCountUp } from '../hooks/useCountUp';
import { getPublicProjects, getAllTestimonials, Project, Testimonial } from '../lib/supabase-api';
import { ArrowRight, ChevronLeft, ChevronRight, Star, ShieldCheck, Award, Building, MapPin, CheckCircle2 } from 'lucide-react';

export default function HomePage() {
  const [featuredProjects, setFeaturedProjects] = useState<Project[]>([]);
  const [testimonials, setTestimonials] = useState<Testimonial[]>([]);
  const [activeTestimonialIdx, setActiveTestimonialIdx] = useState(0);
  const [isHovered, setIsHovered] = useState(false);
  const carouselRef = useRef<HTMLDivElement>(null);
  const [isCarouselHovered, setIsCarouselHovered] = useState(false);

  useEffect(() => {
    // Fetch featured projects
    getPublicProjects().then((res) => {
      setFeaturedProjects(res.filter(p => p.is_featured));
    }).catch(() => {});

    // Fetch testimonials
    getAllTestimonials().then((res) => {
      setTestimonials(res.filter(t => t.status === 'approved'));
    }).catch(() => {});
  }, []);

  // Auto advance featured projects carousel every 3s unless hovered
  useEffect(() => {
    if (isCarouselHovered || featuredProjects.length === 0) return;
    const interval = setInterval(() => {
      if (carouselRef.current) {
        const { scrollLeft, scrollWidth, clientWidth } = carouselRef.current;
        if (scrollLeft + clientWidth >= scrollWidth - 10) {
          carouselRef.current.scrollTo({ left: 0, behavior: 'smooth' });
        } else {
          carouselRef.current.scrollBy({ left: 384, behavior: 'smooth' });
        }
      }
    }, 3000);
    return () => clearInterval(interval);
  }, [isCarouselHovered, featuredProjects.length]);

  // Auto advance testimonials carousel every 6s unless hovered
  useEffect(() => {
    if (testimonials.length <= 1 || isHovered) return;
    const interval = setInterval(() => {
      setActiveTestimonialIdx((prev) => (prev + 1) % testimonials.length);
    }, 5000);
    return () => clearInterval(interval);
  }, [testimonials.length, isHovered]);

  return (
    <div className="space-y-16 pb-16">
      {/* Integrated 100% Full-Screen Edge-to-Edge Hero Banner */}
      <section className="-mt-6">
        <HeroDissolveBanner />
      </section>

      {/* Trust Bar (Animated Stats Counter) */}
      <section className="bg-neutral-charcoal text-neutral-sand py-12 px-6">
        <div className="max-w-6xl mx-auto grid grid-cols-2 md:grid-cols-4 gap-8 text-center">
          <StatBox value={15} suffix="+" label="Years in Business" />
          <StatBox value={120} suffix="+" label="Projects Completed" />
          <StatBox value={450} suffix="k+" label="Sq Ft Built" />
          <StatBox value={8} suffix="" label="Cities Served" />
        </div>
      </section>

      {/* Featured Projects Horizontally Scrollable Carousel */}
      <section 
        className="max-w-7xl mx-auto px-6 space-y-8 relative"
        onMouseEnter={() => setIsCarouselHovered(true)}
        onMouseLeave={() => setIsCarouselHovered(false)}
      >
        <div className="flex flex-col md:flex-row md:items-end justify-between gap-4">
          <div>
            <span className="text-xs uppercase font-semibold tracking-wider text-primary-500">Selected Portfolio</span>
            <h2 className="text-3xl sm:text-4xl font-serif font-bold text-neutral-charcoal">Featured Projects</h2>
          </div>
          <div className="flex items-center space-x-4">
            <div className="hidden md:flex space-x-2">
              <button 
                onClick={() => carouselRef.current?.scrollBy({ left: -384, behavior: 'smooth' })}
                className="w-10 h-10 rounded-full bg-white border border-neutral-200 flex items-center justify-center text-neutral-600 hover:bg-primary-50 hover:text-primary-600 hover:border-primary-200 hover:scale-110 active:scale-95 transition-all shadow-sm"
              >
                <ChevronLeft className="w-5 h-5" />
              </button>
              <button 
                onClick={() => carouselRef.current?.scrollBy({ left: 384, behavior: 'smooth' })}
                className="w-10 h-10 rounded-full bg-white border border-neutral-200 flex items-center justify-center text-neutral-600 hover:bg-primary-50 hover:text-primary-600 hover:border-primary-200 hover:scale-110 active:scale-95 transition-all shadow-sm"
              >
                <ChevronRight className="w-5 h-5" />
              </button>
            </div>
            <Link to="/projects" className="text-primary-600 hover:text-primary-700 font-semibold text-sm flex items-center space-x-1 group">
              <span>View All Projects</span>
              <ArrowRight className="w-4 h-4 group-hover:translate-x-1 transition-transform" />
            </Link>
          </div>
        </div>

        <div 
          ref={carouselRef}
          className="flex space-x-6 overflow-x-auto pb-6 scrollbar-none snap-x snap-mandatory scroll-smooth"
        >
          {featuredProjects.map((project, idx) => {
            const fallbackImages = [
              'https://images.unsplash.com/photo-1541888086903-efdc749911ca?auto=format&fit=crop&w=800&q=80',
              'https://images.unsplash.com/photo-1503387762-592deb58ef4e?auto=format&fit=crop&w=800&q=80',
              'https://images.unsplash.com/photo-1504307651254-35680f356f58?auto=format&fit=crop&w=800&q=80',
              'https://images.unsplash.com/photo-1589939705384-5185137a7f0f?auto=format&fit=crop&w=800&q=80',
              'https://images.unsplash.com/photo-1531834685032-c34bf0d84c77?auto=format&fit=crop&w=800&q=80',
            ];
            const allImages = project.project_images?.length 
              ? project.project_images.map(img => img.image_url) 
              : [defaultCover];

            return (
              <div key={project.id} className="min-w-[300px] sm:min-w-[360px] max-w-[360px] snap-start flex-shrink-0 animate-float-slow perspective-1000" style={{ animationDelay: `${idx * 0.2}s` }}>
                <Link to={`/projects/${project.slug}`} className="group block bg-white rounded-architectural overflow-hidden border border-neutral-concrete shadow-warm hover:shadow-3d-hover card-3d preserve-3d">
                  <div className="relative h-60 overflow-hidden bg-neutral-concrete">
                    <CardImageCarousel images={allImages} alt={project.title} interval={4000 + (idx * 500)} />
                    <span className="absolute top-3 right-3 bg-neutral-charcoal/80 text-neutral-sand text-xs px-2.5 py-1 rounded font-medium uppercase tracking-wider transform translate-z-10">
                      {project.category}
                    </span>
                  </div>
                  <div className="p-5 space-y-2">
                    <div className="flex items-center text-xs text-neutral-500 space-x-1">
                      <MapPin className="w-3.5 h-3.5 text-primary-500" />
                      <span>{project.location}</span>
                    </div>
                    <h3 className="text-lg font-serif font-semibold text-neutral-charcoal group-hover:text-primary-500 transition-colors">
                      {project.title}
                    </h3>
                    <p className="text-xs text-neutral-500 font-medium">Budget: {project.budget_range}</p>
                  </div>
                </Link>
              </div>
            );
          })}
        </div>
      </section>

      {/* Testimonials Carousel */}
      {testimonials.length > 0 && (
        <section
          onMouseEnter={() => setIsHovered(true)}
          onMouseLeave={() => setIsHovered(false)}
          className="bg-primary-50 py-16 px-6 border-y border-primary-200"
        >
          <div className="max-w-4xl mx-auto space-y-8 text-center perspective-1000">
            <span className="text-xs uppercase font-semibold tracking-wider text-primary-600">Client Endorsements</span>
            <h2 className="text-3xl font-serif font-bold text-neutral-charcoal">What Our Homeowners Say</h2>

            <div className="p-8 bg-white rounded-architectural border border-primary-200 shadow-3d card-3d preserve-3d relative overflow-hidden min-h-[250px] flex flex-col justify-center">
              <AnimatePresence mode="wait">
                <motion.div
                  key={activeTestimonialIdx}
                  initial={{ opacity: 0, x: 50, rotateY: 10 }}
                  animate={{ opacity: 1, x: 0, rotateY: 0 }}
                  exit={{ opacity: 0, x: -50, rotateY: -10 }}
                  transition={{ duration: 0.5, ease: "easeOut" }}
                  className="flex flex-col items-center w-full"
                >
                  <div className="flex justify-center space-x-1 text-amber-400 mb-4 transform translate-z-10">
                    {[...Array(testimonials[activeTestimonialIdx].rating)].map((_, i) => (
                      <Star key={i} className="w-5 h-5 fill-current" />
                    ))}
                  </div>
                  <blockquote className="text-lg font-serif text-neutral-700 italic max-w-2xl mx-auto transform translate-z-10">
                    "{testimonials[activeTestimonialIdx].quote}"
                  </blockquote>
                  <p className="mt-4 font-semibold text-neutral-charcoal text-sm transform translate-z-10">
                    — {testimonials[activeTestimonialIdx].client_name}
                  </p>
                </motion.div>
              </AnimatePresence>

              {/* Navigation dots */}
              <div className="flex justify-center space-x-2 mt-6">
                {testimonials.map((_, idx) => (
                  <button
                    key={idx}
                    onClick={() => setActiveTestimonialIdx(idx)}
                    className={`w-2.5 h-2.5 rounded-full transition-all ${
                      idx === activeTestimonialIdx
                        ? 'bg-primary-500 scale-125'
                        : 'bg-neutral-300 hover:bg-neutral-400'
                    }`}
                  />
                ))}
              </div>
            </div>
          </div>
        </section>
      )}

      {/* CTA Band */}
      <section className="max-w-5xl mx-auto px-6 perspective-1000">
        <div className="bg-gradient-to-r from-primary-600 to-primary-800 text-white rounded-architectural p-10 md:p-12 text-center space-y-6 shadow-3d card-3d preserve-3d animate-float-3d">
          <h2 className="text-3xl md:text-4xl font-serif font-bold transform translate-z-10">Ready to Construct Your Vision?</h2>
          <p className="text-primary-100 max-w-xl mx-auto text-base">
            Get an instant cost estimate or speak directly with our principal structural engineers today.
          </p>
          <Link
            to="/contact"
            className="inline-flex items-center space-x-2 px-8 py-4 bg-white text-primary-700 font-bold rounded-architectural hover:bg-neutral-sand transition-all shadow-md transform hover:-translate-y-0.5"
          >
            <span>Get a Free Quote</span>
            <ArrowRight className="w-5 h-5" />
          </Link>
        </div>
      </section>
    </div>
  );
}

function StatBox({ value, suffix, label }: { value: number; suffix: string; label: string }) {
  const count = useCountUp(value, 2000);
  return (
    <div className="space-y-1">
      <p className="text-4xl sm:text-5xl font-serif font-bold text-primary-400">
        {count}{suffix}
      </p>
      <p className="text-xs uppercase tracking-wider text-neutral-400 font-medium">{label}</p>
    </div>
  );
}
