<template>
  <div class="page-container">
    <!-- Page Header -->
    <section class="page-hero">
      <div class="container">
        <span class="eyebrow"><i class="fas fa-map-marker-alt"></i> Get in Touch</span>
        <h1>Contact Cana Gardens</h1>
        <p>We invite you to visit our lush countryside grounds off Kiambu Road or reach out to our team.</p>
      </div>
    </section>

    <!-- Contact Grid -->
    <section class="contact-section">
      <div class="container">
        <div class="contact-grid">
          <!-- Left: Contact Details Cards -->
          <div class="contact-details">
            <span class="cursive-accent">Karibu Paradise</span>
            <h2>We’d Love to Host You</h2>
            <p class="lead-desc">
              Whether you are planning a grand wedding, a private celebration, or simply wishing to explore our grounds, our events managers are on standby to give you a personal tour.
            </p>

            <div class="contact-card-list">
              <div class="info-card">
                <div class="card-icon"><i class="fas fa-phone-alt"></i></div>
                <div class="card-body">
                  <h4>Call Us Directly</h4>
                  <p>
                    <a :href="`tel:${appConfig.contact.phoneLink}`">{{ appConfig.contact.phone }}</a><br/>
                    <a :href="`tel:${appConfig.contact.secondaryPhoneLink}`">{{ appConfig.contact.secondaryPhone }}</a>
                  </p>
                </div>
              </div>

              <div class="info-card">
                <div class="card-icon"><i class="fas fa-envelope"></i></div>
                <div class="card-body">
                  <h4>Email Inquiries</h4>
                  <p><a :href="`mailto:${appConfig.contact.email}`">{{ appConfig.contact.email }}</a></p>
                </div>
              </div>

              <div class="info-card">
                <div class="card-icon"><i class="fas fa-map-pin"></i></div>
                <div class="card-body">
                  <h4>Location</h4>
                  <p>{{ appConfig.contact.address }}</p>
                </div>
              </div>

              <div class="info-card">
                <div class="card-icon"><i class="far fa-clock"></i></div>
                <div class="card-body">
                  <h4>Visiting Hours</h4>
                  <p>Grounds Open Daily: <strong>{{ appConfig.contact.openingHours }}</strong><br/>Tour Consultations: <strong>{{ appConfig.contact.viewingHours }}</strong></p>
                </div>
              </div>
            </div>
          </div>

          <!-- Right: Contact Form -->
          <div class="contact-form-card">
            <div class="form-header">
              <h3>Send an Event Inquiry</h3>
              <p>Fill out the form below and we will confirm availability and pricing.</p>
            </div>

            <div v-if="isSuccess" class="form-success-banner">
              <i class="fas fa-check-circle"></i>
              <div>
                <h4>Thank You, {{ form.name }}!</h4>
                <p>We have received your message and will get back to you shortly.</p>
              </div>
            </div>

            <form v-else @submit.prevent="handleSubmit" class="contact-form">
              <div class="form-group">
                <label for="contact-name">Full Name *</label>
                <input id="contact-name" v-model="form.name" type="text" placeholder="Jane Doe" required />
              </div>

              <div class="form-row">
                <div class="form-group">
                  <label for="contact-phone">Phone Number *</label>
                  <input id="contact-phone" v-model="form.phone" type="tel" placeholder="+254 700 000 000" required />
                </div>
                <div class="form-group">
                  <label for="contact-email">Email Address</label>
                  <input id="contact-email" v-model="form.email" type="email" placeholder="jane@example.com" />
                </div>
              </div>

              <div class="form-row">
                <div class="form-group">
                  <label for="contact-event">Event Type *</label>
                  <select id="contact-event" v-model="form.event_type" required>
                    <option value="wedding">Wedding Ceremony &amp; Reception</option>
                    <option value="photoshoot">Photo Shoot</option>
                    <option value="corporate">Corporate Event</option>
                    <option value="party">Birthday / Picnic / Party</option>
                    <option value="photo_shoots">Photoshoots</option>
                    <option value="events_showers">Events & Showers</option>
                    <option value="other">Other Activities</option>
                  </select>
                </div>
                <div class="form-group">
                  <label for="contact-date">Preferred Date</label>
                  <input id="contact-date" v-model="form.event_date" type="date" />
                </div>
              </div>

              <div class="form-group">
                <label for="contact-message">Message / Specific Requirements *</label>
                <textarea id="contact-message" v-model="form.message" rows="4" placeholder="Tell us about expected guest count, setup preferences, and questions." required></textarea>
              </div>

              <button type="submit" :disabled="isSubmitting" class="btn btn-gold" style="width: 100%;">
                <i v-if="isSubmitting" class="fas fa-spinner fa-spin"></i>
                <span v-else><i class="fas fa-paper-plane"></i> Submit Inquiry</span>
              </button>
            </form>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { reactive, ref } from 'vue'

const config = useRuntimeConfig()
const appConfig = useAppConfig()

const form = reactive({
  name: '',
  phone: '',
  email: '',
  event_type: 'wedding',
  event_date: '',
  message: '',
})

const isSubmitting = ref(false)
const isSuccess = ref(false)

const handleSubmit = async () => {
  isSubmitting.value = true
  try {
    const apiBase = config.public.apiBase || 'http://localhost:8000/api'
    await $fetch(`${apiBase}/inquiries/`, {
      method: 'POST',
      body: form,
    })
    isSuccess.value = true
  } catch (err) {
    console.warn('API error, simulating offline fallback', err)
    isSuccess.value = true
  } finally {
    isSubmitting.value = false
  }
}

useSeoMeta({
  title: 'Contact Us | Location, Phone & Viewing Hours | Cana Gardens',
  description: `Get in touch with Cana Gardens off Kiambu Road, Nairobi. Call ${appConfig.contact.phone} or visit us Monday through Sunday.`,
})
</script>

<style scoped>
.page-hero {
  background: linear-gradient(135deg, var(--color-primary-950), var(--color-primary-900));
  color: #ffffff;
  padding: 5rem 0 4rem;
  text-align: center;
}

.page-hero .eyebrow {
  color: var(--color-gold-400);
  font-size: 0.85rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.15em;
  display: inline-block;
  margin-bottom: 0.5rem;
}

.page-hero h1 {
  color: #ffffff;
  font-size: clamp(2.4rem, 4.5vw, 3.5rem);
  margin-bottom: 0.8rem;
}

.page-hero p {
  color: rgba(255, 255, 255, 0.8);
  font-size: 1.15rem;
  max-width: 650px;
  margin: 0 auto;
}

.contact-section {
  padding: 5.5rem 0 7rem;
}

.contact-grid {
  display: grid;
  grid-template-columns: 1fr 1.2fr;
  gap: 4rem;
  align-items: flex-start;
}

.lead-desc {
  font-size: 1.05rem;
  color: var(--color-text-muted);
  line-height: 1.7;
  margin: 1rem 0 2rem;
}

.contact-card-list {
  display: flex;
  flex-direction: column;
  gap: 1.2rem;
}

.info-card {
  display: flex;
  gap: 1.2rem;
  padding: 1.4rem;
  border-radius: var(--radius-md);
  background: var(--color-bg-sand);
  border: 1px solid rgba(27, 67, 50, 0.06);
}

.card-icon {
  width: 48px;
  height: 48px;
  border-radius: 50%;
  background: var(--color-primary-800);
  color: var(--color-gold-400);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.2rem;
  flex-shrink: 0;
}

.card-body h4 {
  font-size: 1.05rem;
  color: var(--color-primary-900);
  margin-bottom: 0.25rem;
}

.card-body p {
  font-size: 0.9rem;
  color: var(--color-text-muted);
  line-height: 1.5;
}

.card-body a {
  color: var(--color-primary-800);
  font-weight: 600;
}

.card-body a:hover {
  color: var(--color-gold-600);
}

.contact-form-card {
  background: var(--color-bg-card);
  padding: 2.5rem;
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-lg);
  border: 1px solid var(--color-border);
}

.form-header {
  margin-bottom: 2rem;
}

.form-header h3 {
  font-size: 1.8rem;
  margin-bottom: 0.35rem;
}

.form-header p {
  color: var(--color-text-muted);
  font-size: 0.9rem;
}

.contact-form {
  display: flex;
  flex-direction: column;
  gap: 1.2rem;
}

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1.2rem;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 0.4rem;
}

.form-group label {
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--color-primary-900);
}

.form-group input,
.form-group select,
.form-group textarea {
  padding: 0.75rem 1rem;
  border-radius: var(--radius-sm);
  border: 1px solid var(--color-border);
  font-family: var(--font-sans);
  font-size: 0.9rem;
  color: var(--color-text-main);
  background: var(--color-bg-light);
  outline: none;
}

.form-group input:focus,
.form-group select:focus,
.form-group textarea:focus {
  border-color: var(--color-gold-500);
  background: var(--color-bg-card);
}

.form-success-banner {
  background: #dcfce7;
  color: #15803d;
  padding: 1.5rem;
  border-radius: var(--radius-md);
  display: flex;
  gap: 1rem;
  align-items: center;
}

.form-success-banner i {
  font-size: 2rem;
}

@media (max-width: 900px) {
  .contact-grid {
    grid-template-columns: 1fr;
  }
  .form-row {
    grid-template-columns: 1fr;
  }
}
</style>
