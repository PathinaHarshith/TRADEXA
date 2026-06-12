// Tradexa Technologies — Custom Client Interactions

document.addEventListener('DOMContentLoaded', function() {
  
  // ── MOBILE NAVBAR MENU TOGGLE ──
  const mobileMenuBtn = document.getElementById('mobileMenuBtn');
  const navbarLinks = document.getElementById('navbarLinks');

  if (mobileMenuBtn && navbarLinks) {
    mobileMenuBtn.addEventListener('click', function(e) {
      e.stopPropagation();
      navbarLinks.classList.toggle('mobile-open');
      mobileMenuBtn.classList.toggle('active');
    });

    // Close menu when clicking outside of it
    document.addEventListener('click', function(e) {
      if (!navbarLinks.contains(e.target) && !mobileMenuBtn.contains(e.target)) {
        navbarLinks.classList.remove('mobile-open');
        mobileMenuBtn.classList.remove('active');
      }
    });
  }

  // ── AUTO-DISMISS ALERT TOASTS ──
  // Auto-fade out messages after 5 seconds
  setTimeout(function() {
    const alertsContainer = document.getElementById('alertsContainer');
    if (alertsContainer) {
      alertsContainer.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
      alertsContainer.style.opacity = '0';
      alertsContainer.style.transform = 'translateY(-20px)';
      
      // Physically remove from DOM after transition finishes
      setTimeout(function() {
        alertsContainer.remove();
      }, 600);
    }
  }, 5000);

  // ── NON-ADMIN PROTECTION FOR ADD PRODUCT BUTTONS ──
  const adminRequiredModal = document.getElementById('adminRequiredModal');
  const closeAdminModalBtn = document.getElementById('closeAdminModalBtn');

  document.addEventListener('click', function(e) {
    const trigger = e.target.closest('.add-product-trigger');
    if (trigger) {
      const isAdmin = trigger.getAttribute('data-is-admin') === 'true';
      if (!isAdmin) {
        e.preventDefault();
        e.stopPropagation();
        if (adminRequiredModal) {
          adminRequiredModal.classList.add('active');
        }
      }
    }
  });

  if (closeAdminModalBtn && adminRequiredModal) {
    closeAdminModalBtn.addEventListener('click', function() {
      adminRequiredModal.classList.remove('active');
    });

    // Close when clicking on the overlay background
    adminRequiredModal.addEventListener('click', function(e) {
      if (e.target === adminRequiredModal) {
        adminRequiredModal.classList.remove('active');
      }
    });
  }

});
