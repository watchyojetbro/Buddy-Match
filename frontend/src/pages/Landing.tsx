import { useEffect, useRef, useState } from 'react'
import { Link } from 'react-router-dom'

const featureMessages = [
  'Create a matching session with simple shareable links.',
  'Collect student backgrounds, languages, and expectations.',
  'See suggested matches based on compatibility.',
  'Stay in control and approve final pairings.',
]

export default function Landing() {
  const featureSectionRef = useRef<HTMLElement>(null)
  const [activeFeatureIndex, setActiveFeatureIndex] = useState(0)

  useEffect(() => {
    const section = featureSectionRef.current
    if (!section) return

    const handleScroll = () => {
      const rect = section.getBoundingClientRect()
      const sectionTop = rect.top
      const sectionHeight = rect.height
      const viewportHeight = window.innerHeight
      let progress = -sectionTop / (sectionHeight - viewportHeight)
      if (progress < 0) progress = 0
      if (progress > 1) progress = 1
      const index = Math.min(
        Math.floor(progress * featureMessages.length),
        featureMessages.length - 1,
      )
      setActiveFeatureIndex(index)
    }

    window.addEventListener('scroll', handleScroll, { passive: true })
    handleScroll()
    return () => window.removeEventListener('scroll', handleScroll)
  }, [])

  return (
    <div className="min-h-screen flex flex-col">
      {/* Hero */}
      <header className="flex flex-col min-h-screen w-full pt-24 pb-24 justify-center px-6 md:px-12">
        <div className="max-w-7xl mx-auto w-full grid grid-cols-1 lg:grid-cols-12 gap-16 items-center">
          <div className="lg:col-span-6 flex flex-col items-start">
            <h1 className="text-5xl md:text-6xl lg:text-7xl font-medium tracking-tight text-white mb-6 leading-[1.1]">
              Run Your Buddy Program from One Platform
            </h1>
            <p className="text-xl text-slate-400 mb-10 max-w-xl leading-relaxed">
              Launch sessions, collect student information, review smart match
              suggestions, and approve final pairings, all in one streamlined
              dashboard.
            </p>
            <Link
              to="/create-session"
              className="inline-flex items-center justify-center gap-2 bg-white text-black px-8 py-4 rounded-full text-base font-medium transition-all hover:bg-slate-200 hover:scale-[1.02]"
            >
              Start matching session
            </Link>
          </div>
          <div className="lg:col-span-6 hidden md:flex justify-center">
            <div className="w-full max-w-lg h-72 rounded-2xl overflow-hidden border border-slate-800">
              <img
                src="/landing.jpg"
                alt="BuddyMatch Landing Page Pic"
                className="w-full h-full object-cover"
              />
            </div>
          </div>
        </div>
      </header>

      {/* Scroll section - tall so progress moves 0→1 as you scroll through it */}
      <section
        ref={featureSectionRef}
        className="relative w-full h-[400vh]"
      >
        <div className="sticky top-0 h-screen flex flex-col items-center justify-center px-6 md:px-12 max-w-4xl mx-auto">
          <div className="flex flex-col gap-8 md:gap-12 w-full text-left">
            {featureMessages.map((text, index) => (
              <h2
                key={index}
                className={`text-3xl md:text-5xl lg:text-6xl font-medium tracking-tight transition-all duration-700 leading-[1.1] ${
                  index === activeFeatureIndex
                    ? 'text-white opacity-100'
                    : 'opacity-40 bg-gradient-to-r from-emerald-500 to-purple-500 bg-clip-text text-transparent'
                }`}
              >
                {text}
              </h2>
            ))}
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="py-12 border-t border-white/5 text-center text-sm text-slate-500 font-medium mt-auto">
        <div className="max-w-7xl mx-auto px-6 flex flex-col md:flex-row justify-between items-center gap-4">
          <span>BuddyMatch Platform</span>
          <p> 2026 BuddyMatch · Student project</p>
        </div>
      </footer>
    </div>
  )
}
