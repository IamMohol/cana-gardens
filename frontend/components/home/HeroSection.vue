<template>
  <section class="hero-section">
    <div class="container hero-container">
      <!-- Left Content Column -->
      <div class="hero-text-col" data-aos="fade-right">
        <div class="hero-badge" data-aos="fade-down">
          <i class="fas fa-certificate"></i> Multiple Award-Winning Venue
        </div>
        
        <h1 class="hero-title" data-aos="fade-up">
          Welcome to
        </h1>
        
        <div class="hero-divider" data-aos="fade-up" data-aos-delay="100">
          <span class="hero-divider-line"></span>
          <span class="hero-divider-cursive">Cana Gardens</span>
        </div>

        <p class="hero-description" data-aos="fade-up" data-aos-delay="200">
          The stunning countryside wedding venue you thought you would never find. Located only 10KM from Nairobi, the views are breathtaking and offer the perfect setting for you to tie the knot and celebrate all in one location!
        </p>

        <div class="hero-actions" data-aos="fade-up" data-aos-delay="300">
          <NuxtLink to="/about" class="btn btn-primary">
            About Us <i class="fas fa-arrow-right"></i>
          </NuxtLink>
          <button @click="$emit('open-booking')" class="btn btn-gold">
            <i class="fas fa-calendar-alt"></i> Reserve a Date
          </button>
        </div>

        <div class="hero-stats" data-aos="fade-up" data-aos-delay="400">
          <div class="stat-box">
            <strong>10 KM</strong>
            <span>From Nairobi CBD</span>
          </div>
          <div class="stat-box">
            <strong>400+</strong>
            <span>Secure Car Parking</span>
          </div>
          <div class="stat-box">
            <strong>2 Lawns</strong>
            <span>Ceremony &amp; Reception</span>
          </div>
        </div>
      </div>

      <!-- Right Carousel Column -->
      <div class="hero-carousel-col" data-aos="fade-left">
        <div class="carousel-card">
          <div class="carousel-track">
            <div 
              v-for="(slide, index) in slides" 
              :key="slide.id || index"
              class="carousel-slide"
              :class="{ 'active': activeIndex === index }"
            >
              <img :src="slide.image_url" :alt="slide.title || 'Cana Gardens Venue'" loading="eager" />
              <div class="slide-caption">
                <span>{{ slide.title || 'Cana Gardens Nairobi' }}</span>
              </div>
            </div>
          </div>

          <!-- Carousel Controls -->
          <div class="carousel-controls">
            <button @click="prevSlide" class="carousel-btn prev" aria-label="Previous Slide">
              <i class="fas fa-chevron-left"></i>
            </button>
            <div class="carousel-dots">
              <span 
                v-for="(_, idx) in slides" 
                :key="idx" 
                class="dot"
                :class="{ 'active': activeIndex === idx }"
                @click="activeIndex = idx"
              ></span>
            </div>
            <button @click="nextSlide" class="carousel-btn next" aria-label="Next Slide">
              <i class="fas fa-chevron-right"></i>
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Asymmetrical Bottom Wave Divider -->
    <div class="shape-divider-bottom" data-negative="true">
      <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 100" preserveAspectRatio="none">
        <path class="shape-fill" d="M615.2,96.7C240.2,97.8,0,18.9,0,0v100h1000V0C1000,19.2,989.8,96,615.2,96.7z"/>
      </svg>
    </div>
  </section>
</template>

<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue'

const props = defineProps<{
  slides?: Array<{ id?: number; title?: string; image_url: string }>
}>()

defineEmits(['open-booking'])

const defaultSlides = [
  { id: 1, title: 'Lush Manicured Lawns', image_url: 'https://canagardens.co.ke/wp-content/uploads/2022/01/Paradise-Gardens-view.jpeg' },
  { id: 2, title: 'Countryside View & Floating Deck', image_url: 'https://canagardens.co.ke/wp-content/uploads/2022/01/Paradise-Gardens-scaled.jpg' },
  { id: 3, title: 'Wedding Ceremonies & Receptions', image_url: 'https://canagardens.co.ke/wp-content/uploads/elementor/thumbs/Paradise-Gardens-weddings-events-scaled-pjlia5mw353fr3ks278c0zxa7ce40gqk5pbnwpvzew.jpg' },
  { id: 4, title: 'Corporate Events & Galas', image_url: 'https://canagardens.co.ke/wp-content/uploads/elementor/thumbs/Paradise-Gardens-corporate-events-scaled-pjli9mu4agdpawc33z3sn4o2bmyrqinxf49yb6nuvc.jpg' },
]

const slides = computed(() => props.slides && props.slides.length > 0 ? props.slides : defaultSlides)

const activeIndex = ref(0)
let timer: any = null

const nextSlide = () => {
  activeIndex.value = (activeIndex.value + 1) % slides.value.length
}

const prevSlide = () => {
  activeIndex.value = (activeIndex.value - 1 + slides.value.length) % slides.value.length
}

onMounted(() => {
  timer = setInterval(nextSlide, 4500)
})

onUnmounted(() => {
  if (timer) clearInterval(timer)
})
</script>

<style scoped>
.hero-section {
  position: relative;
  background: linear-gradient(135deg, #f7f9f7 0%, #eef5f1 100%);
  padding: 4.5rem 0 7rem;
  overflow: hidden;
}

.hero-container {
  display: grid;
  grid-template-columns: 1.1fr 1fr;
  gap: 3.5rem;
  align-items: center;
  position: relative;
  z-index: 5;
}

.hero-badge {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  background: rgba(197, 155, 39, 0.12);
  color: var(--color-gold-600);
  font-size: 0.8rem;
  font-weight: 600;
  padding: 0.35rem 0.9rem;
  border-radius: var(--radius-full);
  margin-bottom: 1.2rem;
}

.hero-title {
  font-family: var(--font-sans);
  font-size: clamp(2.6rem, 5vw, 4.2rem);
  color: var(--color-primary-950);
  font-weight: 700;
  line-height: 1.1;
  letter-spacing: -0.02em;
}

.hero-divider {
  display: flex;
  align-items: center;
  gap: 1rem;
  margin: 0.3rem 0 1.5rem;
}

.hero-divider-line {
  height: 2px;
  width: 60px;
  background: var(--color-gold-400);
}

.hero-divider-cursive {
  font-family: var(--font-cursive);
  font-size: 3.2rem;
  color: var(--color-gold-500);
  line-height: 1;
}

.hero-description {
  font-size: 1.1rem;
  color: var(--color-text-muted);
  line-height: 1.7;
  margin-bottom: 2rem;
  max-width: 540px;
}

.hero-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 1.2rem;
  margin-bottom: 2.5rem;
}

.hero-stats {
  display: flex;
  gap: 2rem;
  padding-top: 1.8rem;
  border-top: 1px solid rgba(27, 67, 50, 0.12);
}

.stat-box {
  display: flex;
  flex-direction: column;
}

.stat-box strong {
  font-family: var(--font-serif);
  font-size: 1.6rem;
  color: var(--color-primary-900);
}

.stat-box span {
  font-size: 0.775rem;
  color: var(--color-text-muted);
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

/* Carousel - Modern Display */
.carousel-card {
  position: relative;
  border-radius: 24px;
  overflow: hidden;
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.08);
  background: #ffffff;
  aspect-ratio: 4 / 4.5;
  border: 8px solid #ffffff;
  transform: translateY(0);
  transition: transform 0.4s ease, box-shadow 0.4s ease;
}

.carousel-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 30px 60px rgba(0, 0, 0, 0.12);
}

.carousel-track {
  position: relative;
  width: 100%;
  height: 100%;
  border-radius: 16px;
  overflow: hidden;
}

.carousel-slide {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  opacity: 0;
  transition: opacity 1s cubic-bezier(0.4, 0, 0.2, 1); /* Slower, more elegant fade */
}

.carousel-slide.active {
  opacity: 1;
}

.carousel-slide img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 6s ease; /* Subtle zoom effect */
}

.carousel-slide.active img {
  transform: scale(1.05);
}

.slide-caption {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  padding: 5rem 1.5rem 4rem; /* Extra padding for gradient and controls */
  background: linear-gradient(to top, rgba(6, 43, 32, 0.95), rgba(6, 43, 32, 0.4), transparent);
  color: #ffffff;
  font-size: 1.15rem;
  font-family: var(--font-serif); /* Use serif for elegant caption */
  text-align: center;
  font-weight: 500;
  letter-spacing: 0.02em;
}

.carousel-controls {
  position: absolute;
  bottom: 1.5rem;
  left: 0;
  right: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 1.2rem;
  z-index: 10;
}

.carousel-btn {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.85);
  color: var(--color-primary-900);
  border: none;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  font-size: 0.8rem;
  transition: all var(--transition-fast);
}

.carousel-btn:hover {
  background: #ffffff;
  transform: scale(1.1);
}

.carousel-dots {
  display: flex;
  gap: 0.4rem;
}

.dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.5);
  cursor: pointer;
  transition: all var(--transition-fast);
}

.dot.active {
  width: 22px;
  border-radius: 4px;
  background: var(--color-gold-400);
}

@media (max-width: 960px) {
  .hero-container {
    grid-template-columns: 1fr;
    gap: 2.5rem;
  }
}
</style>
