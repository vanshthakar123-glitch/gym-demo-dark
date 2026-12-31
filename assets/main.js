/* THE GYM CLUB — local, dependency-free demo interactions. */
(() => {
  'use strict';
  const $ = (s, root = document) => root.querySelector(s);
  const $$ = (s, root = document) => Array.from(root.querySelectorAll(s));
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  const toggle = $('.menu-toggle'), nav = $('#primary-nav');
  const menuOpen = () => toggle?.getAttribute('aria-expanded') === 'true';
  function setMenu(open, focus = false) {
    if (!toggle || !nav) return;
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? 'Close navigation' : 'Open navigation');
    nav.classList.toggle('open', open);
    if (focus) (open ? $('a', nav) : toggle)?.focus();
  }
  toggle?.addEventListener('click', () => setMenu(!menuOpen(), true));
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && menuOpen()) setMenu(false, true);
  });
  document.addEventListener('click', e => {
    if (menuOpen() && !nav?.contains(e.target) && !toggle?.contains(e.target)) setMenu(false);
  });
  $$('a', nav || document.createElement('nav')).forEach(a => a.addEventListener('click', () => setMenu(false)));
  window.matchMedia('(min-width: 1061px)').addEventListener('change', e => { if (e.matches) setMenu(false); });

  const progress = $('.progress');
  let scrollTick = false;
  function updateProgress() {
    const max = document.documentElement.scrollHeight - window.innerHeight;
    if (progress) progress.style.transform = 'scaleX(' + (max > 0 ? Math.max(0,Math.min(1,window.scrollY / max)) : 0) + ')';
    scrollTick = false;
  }
  window.addEventListener('scroll', () => {
    if (!scrollTick) { scrollTick = true; requestAnimationFrame(updateProgress); }
  }, { passive: true });
  window.addEventListener('resize', updateProgress);
  updateProgress();
  $$('[data-year]').forEach(el => el.textContent = new Date().getFullYear());
  const reveals = $$('.reveal');
  if ('IntersectionObserver' in window && !reduce.matches) {
    const observer = new IntersectionObserver((entries) => entries.forEach(entry => {
      if (entry.isIntersecting) { entry.target.classList.add('visible'); observer.unobserve(entry.target); }
    }), { threshold: 0.08, rootMargin: '0px 0px 25px 0px' });
    reveals.forEach(el => observer.observe(el));
  } else reveals.forEach(el => el.classList.add('visible'));

  function activate(buttons, selected) {
    buttons.forEach(button => {
      const isActive = button === selected;
      button.classList.toggle('active', isActive);
      button.setAttribute('aria-pressed', String(isActive));
    });
  }
  const programButtons = $$('[data-program-filter]'), cards = $$('[data-cat]');
  programButtons.forEach(button => button.addEventListener('click', () => {
    activate(programButtons, button);
    const value = button.dataset.programFilter;
    cards.forEach(card => {
      const show = value === 'All' || card.dataset.cat === value;
      card.hidden = !show;
      if (show) card.classList.add('visible');
    });
  }));

  const schedules = {
    Monday: [['06:30','Strength Foundations','Strength','50 min','ALL LEVELS'],['12:30','Midday Reset','Mobility','30 min','ALL LEVELS'],['18:00','Engine Room','Conditioning','45 min','ALL LEVELS']],
    Tuesday: [['07:00','Power & Pace','Conditioning','40 min','ALL LEVELS'],['17:30','Full Body Strength','Strength','50 min','ALL LEVELS'],['19:00','Release & Recover','Mobility','35 min','ALL LEVELS']],
    Wednesday: [['06:30','Strength Foundations','Strength','50 min','ALL LEVELS'],['13:00','Mobility Flow','Mobility','35 min','ALL LEVELS'],['18:30','Engine Room','Conditioning','45 min','ALL LEVELS']],
    Thursday: [['07:00','Conditioning Circuit','Conditioning','45 min','ALL LEVELS'],['17:30','Technique Club','Strength','45 min','ALL LEVELS'],['19:15','Stretch & Restore','Mobility','30 min','ALL LEVELS']],
    Friday: [['06:30','Full Body Strength','Strength','50 min','ALL LEVELS'],['12:30','Midday Reset','Mobility','30 min','ALL LEVELS'],['18:00','Friday Circuit','Conditioning','45 min','ALL LEVELS']],
    Saturday: [['08:00','Weekend Strength','Strength','60 min','ALL LEVELS'],['10:00','Team Conditioning','Conditioning','45 min','ALL LEVELS'],['16:30','Mobility Flow','Mobility','40 min','ALL LEVELS']],
    Sunday: [['08:30','Easy Conditioning','Conditioning','40 min','ALL LEVELS'],['10:00','Release & Recover','Mobility','40 min','ALL LEVELS']]
  };
  let day = 'Monday';
  const dayButtons = $$('[data-day]'), category = $('#schedule-category'), scheduleOutput = $('#schedule-results'), scheduleHeading = $('#schedule-heading');
  const arrowSvg = '<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M5 12h14m-6-6 6 6-6 6" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  function renderSchedule() {
    if (!scheduleOutput || !scheduleHeading || !category) return;
    const type = category.value;
    const classes = schedules[day].filter(c => type === 'All' || c[2] === type);
    scheduleHeading.textContent = day.toUpperCase() + ' / TIMETABLE';
    scheduleOutput.replaceChildren();
    if (!classes.length) {
      const empty = document.createElement('p');
      empty.className = 'schedule-empty';
      empty.textContent = 'No sample classes for this selection. Try another day or training type.';
      scheduleOutput.append(empty);
      return;
    }
    classes.forEach(([time,name,group,length,level]) => {
      const row = document.createElement('article');
      row.className = 'schedule-row';
      row.innerHTML = '<span class="time">' + time + '</span><div><strong>' + name + '</strong><span>' + group + ' · ' + length + '</span></div><span class="class-level">' + level + '</span>';
      const a = document.createElement('a');
      const params = new URLSearchParams({program:group,day,time:time});
      a.className = 'button button-secondary';
      a.href = 'trial.html?' + params.toString();
      a.innerHTML = 'PLAN A TRIAL ' + arrowSvg;
      row.append(a);
      scheduleOutput.append(row);
    });
  }
  dayButtons.forEach(button => button.addEventListener('click', () => { day = button.dataset.day; activate(dayButtons, button); renderSchedule(); }));
  category?.addEventListener('change', renderSchedule);
  renderSchedule();

  const billingButtons = $$('[data-billing]');
  const format = n => new Intl.NumberFormat('en-IN', {maximumFractionDigits:0}).format(Number(n));
  billingButtons.forEach(button => button.addEventListener('click', () => {
    activate(billingButtons, button);
    const annual = button.dataset.billing === 'annual';
    $$('[data-monthly]').forEach(rate => {
      const value = annual ? rate.dataset.annual : rate.dataset.monthly;
      rate.textContent = format(value);
      const caption = rate.closest('.plan-card')?.querySelector('[data-price-note]');
      if (caption) caption.textContent = annual ? '₹' + format(Number(value) * 12) + ' / year · example' : 'Illustrative monthly rate';
    });
  }));

  const galleryButtons = $$('[data-gallery-filter]'), galleryItems = $$('[data-gallery-category]');
  const dialog = $('#lightbox'), dialogImg = $('#lightbox-image'), dialogTitle = $('#lightbox-title'), dialogCount = $('#lightbox-count');
  let currentImage = 0, priorFocus = null;
  const filteredItems = () => galleryItems.filter(el => !el.hidden);
  galleryButtons.forEach(button => button.addEventListener('click', () => {
    activate(galleryButtons, button);
    galleryItems.forEach(card => {
      const show = button.dataset.galleryFilter === 'All' || button.dataset.galleryFilter === card.dataset.galleryCategory;
      card.hidden = !show;
      if (show) card.classList.add('visible');
    });
  }));
  function paintImage(index) {
    const images = filteredItems();
    if (!images.length || !dialogImg || !dialogTitle || !dialogCount) return;
    currentImage = (index + images.length) % images.length;
    const item = images[currentImage];
    dialogImg.src = item.dataset.image;
    dialogImg.alt = item.dataset.title + ' concept photograph';
    dialogTitle.textContent = item.dataset.title;
    dialogCount.textContent = String(currentImage + 1).padStart(2,'0') + ' / ' + String(images.length).padStart(2,'0');
  }
  galleryItems.forEach(item => item.addEventListener('click', () => {
    if (!dialog || typeof dialog.showModal !== 'function') return;
    priorFocus = item;
    paintImage(filteredItems().indexOf(item));
    dialog.showModal();
    $('.close-lightbox')?.focus();
  }));
  $('.close-lightbox')?.addEventListener('click', () => dialog?.close());
  $('.prev-photo')?.addEventListener('click', () => paintImage(currentImage - 1));
  $('.next-photo')?.addEventListener('click', () => paintImage(currentImage + 1));
  dialog?.addEventListener('keydown', e => {
    if (e.key === 'ArrowLeft') { e.preventDefault(); paintImage(currentImage - 1); }
    if (e.key === 'ArrowRight') { e.preventDefault(); paintImage(currentImage + 1); }
  });
  dialog?.addEventListener('click', e => { if (e.target === dialog) dialog.close(); });
  dialog?.addEventListener('close', () => priorFocus?.focus());

  // Trial preview: no fetch, endpoint, persistence or actual booking.
  const form = $('#trial-form'), summary = $('#trial-summary'), summaryDetails = $('#summary-details');
  if (form && summary && summaryDetails) {
    const trialParams = new URLSearchParams(location.search);
    const assign = (id,value) => {
      const select = $(id);
      if (value && select && Array.from(select.options).some(o => o.value === value)) select.value = value;
    };
    assign('#trial-program', trialParams.get('program'));
    assign('#trial-day', trialParams.get('day'));
    assign('#trial-plan', trialParams.get('plan'));
    const time = trialParams.get('time');
    if (time && /^\d{2}:\d{2}$/.test(time)) {
      const hour = Number(time.split(':')[0]);
      if (hour >= 6 && hour < 10) assign('#trial-time', 'Morning (6–10 AM)');
      else if (hour >= 10 && hour < 16) assign('#trial-time','Daytime (10 AM–4 PM)');
      else if (hour >= 16 && hour <= 21) assign('#trial-time','Evening (4–9 PM)');
    }
    form.addEventListener('submit', e => {
      e.preventDefault();
      if (!form.checkValidity()) { form.reportValidity(); return; }
      const nameEl = $('#trial-name'), sampleName = nameEl.value.trim();
      if (!sampleName) { nameEl.setCustomValidity('Enter a sample name.'); nameEl.reportValidity(); return; }
      const getLabel = id => $(id).selectedOptions[0]?.textContent || 'Not sure yet';
      $('#summary-title').textContent = sampleName + '’s example visit';
      const pairs = [['Experience',getLabel('#trial-experience')],['Training style',getLabel('#trial-program')],['Preferred day',getLabel('#trial-day')],['Preferred time',getLabel('#trial-time')],['Membership interest',getLabel('#trial-plan')]];
      summaryDetails.replaceChildren();
      pairs.forEach(([label,value]) => {
        const row = document.createElement('div'), term = document.createElement('dt'), details = document.createElement('dd');
        term.textContent = label; details.textContent = value; row.append(term,details); summaryDetails.append(row);
      });
      form.hidden = true; summary.hidden = false; summary.focus({preventScroll:true});
      summary.scrollIntoView({block:'nearest',behavior:reduce.matches?'auto':'smooth'});
    });
    $('#trial-name')?.addEventListener('input', e => e.target.setCustomValidity(''));
    $('#edit-trial')?.addEventListener('click', () => { summary.hidden = true; form.hidden = false; $('#trial-program')?.focus(); });
    // Enable fields only after the local submit handler is installed.
    const fieldset = $('fieldset',form);
    if (fieldset) fieldset.disabled = false;
  }
})();
