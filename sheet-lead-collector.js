/**
 * =========================================================================
 * PROPNEXUS — CENTRALIZED GOOGLE SHEETS LEAD COLLECTOR
 * =========================================================================
 * 
 * To connect your Google Sheet:
 * 1. Open Google Sheets -> Extensions -> Apps Script.
 * 2. Paste the code from `google-apps-script.gs` and deploy as Web App (Access: Anyone).
 * 3. Replace the placeholder below with your deployed Web App URL:
 */
const GOOGLE_SHEETS_SCRIPT_URL = "YOUR_GOOGLE_APPS_SCRIPT_WEB_APP_URL_HERE";

/**
 * Universal dispatcher function to send leads to Google Sheets.
 * @param {Object} leadData - Object containing name, email, phone, interest, etc.
 * @param {String} formType - Identifier for sheet categorization (e.g. 'Brochure Download', 'Contact Inquiry')
 * @returns {Promise<Object>}
 */
async function sendLeadToGoogleSheets(leadData, formType = "General Inquiry") {
  const payload = {
    formType: formType,
    timestamp: new Date().toISOString(),
    sourcePage: window.location.pathname.split('/').pop() || 'index.html',
    ...leadData
  };

  // 1. Always cache locally in localStorage so leads are never lost offline
  try {
    const cachedLeads = JSON.parse(localStorage.getItem('propnexus_leads_vault') || '[]');
    cachedLeads.push(payload);
    localStorage.setItem('propnexus_leads_vault', JSON.stringify(cachedLeads));
  } catch (cacheErr) {
    console.warn('[PropNexus Vault]: Local caching notice:', cacheErr);
  }

  // 2. Check if user configured a real Google Apps Script endpoint
  const isEndpointConfigured = GOOGLE_SHEETS_SCRIPT_URL &&
    GOOGLE_SHEETS_SCRIPT_URL !== "YOUR_GOOGLE_APPS_SCRIPT_WEB_APP_URL_HERE" &&
    GOOGLE_SHEETS_SCRIPT_URL.startsWith("https://script.google.com");

  if (!isEndpointConfigured) {
    console.info(
      "%c[PropNexus Google Sheets]%c Ready! To stream leads directly to Google Sheets, paste your Apps Script URL into `assets/js/sheet-lead-collector.js`.\nPayload ready:",
      "background: #14120F; color: #C49E4A; font-weight: bold; padding: 3px 6px; border-radius: 3px;",
      "color: inherit;",
      payload
    );
    return { status: "cached_locally", payload: payload };
  }

  // 3. Dispatch to Google Apps Script Web App
  try {
    // We send as standard JSON string via POST.
    // Google Apps Script doPost(e) reads e.postData.contents.
    // mode: 'no-cors' ensures the browser never blocks the request due to CORS redirects.
    await fetch(GOOGLE_SHEETS_SCRIPT_URL, {
      method: "POST",
      mode: "no-cors",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify(payload)
    });

    console.log("[PropNexus Google Sheets]: Lead successfully dispatched to Google Sheet.", payload);
    return { status: "sent", payload: payload };
  } catch (networkError) {
    console.warn("[PropNexus Google Sheets]: Network dispatch error (lead retained in local vault):", networkError);
    return { status: "fallback_saved", error: networkError, payload: payload };
  }
}

// Attach to window for global access across all pages
window.sendLeadToGoogleSheets = sendLeadToGoogleSheets;
window.GOOGLE_SHEETS_SCRIPT_URL = GOOGLE_SHEETS_SCRIPT_URL;
