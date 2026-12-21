/**
 * Core browser/device fingerprinting + geolocation helpers used by every
 * template. Templates only rely on two entry points, both unchanged:
 *   - information(): posts browser/device info to info_handler.php
 *   - locate(callback, errCallback): requests geolocation, then posts the
 *     result to result_handler.php / error_handler.php
 */

function detectBrowser(userAgent) {
  const markers = [' Firefox/', ' Edg/', ' Chrome/', ' Safari/'];
  for (const marker of markers) {
    const idx = userAgent.indexOf(marker);
    if (idx !== -1) {
      const rest = userAgent.substring(idx + 1).split(' ');
      return rest[0];
    }
  }
  return 'Not Available';
}

function detectGpu() {
  const canvas = document.createElement('canvas');
  let gl;
  try {
    gl = canvas.getContext('webgl') || canvas.getContext('experimental-webgl');
  } catch (e) {
    gl = null;
  }

  if (!gl) {
    return { vendor: 'Not Available', renderer: 'Not Available' };
  }

  const debugInfo = gl.getExtension('WEBGL_debug_renderer_info');
  if (!debugInfo) {
    return { vendor: 'Not Available', renderer: 'Not Available' };
  }

  return {
    vendor: gl.getParameter(debugInfo.UNMASKED_VENDOR_WEBGL) || 'Not Available',
    renderer: gl.getParameter(debugInfo.UNMASKED_RENDERER_WEBGL) || 'Not Available',
  };
}

function detectOs(userAgent) {
  const upToParen = userAgent.substring(0, userAgent.indexOf(')'));
  const os = upToParen.split(';')[1];
  return os ? os.trim() : 'Not Available';
}

function postForm(url, data) {
  const body = new URLSearchParams(data);
  return fetch(url, {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body,
  });
}

function information() {
  const gpu = detectGpu();

  const payload = {
    Ptf: navigator.platform,
    Brw: detectBrowser(navigator.userAgent),
    Cc: navigator.hardwareConcurrency ?? 'Not Available',
    Ram: navigator.deviceMemory ?? 'Not Available',
    Ven: gpu.vendor,
    Ren: gpu.renderer,
    Ht: window.screen.height,
    Wd: window.screen.width,
    Os: detectOs(navigator.userAgent),
  };

  postForm('info_handler.php', payload).catch(() => {});
}

function describeGeolocationError(error) {
  switch (error.code) {
    case error.PERMISSION_DENIED:
      return 'User denied the request for Geolocation';
    case error.POSITION_UNAVAILABLE:
      return 'Location information is unavailable';
    case error.TIMEOUT:
      alert('Please set your location mode on high accuracy...');
      return 'The request to get user location timed out';
    default:
      return 'An unknown error occurred';
  }
}

function withUnit(value, unit) {
  return value || value === 0 ? `${value} ${unit}` : 'Not Available';
}

function locate(callback, errCallback) {
  if (!navigator.geolocation) {
    return;
  }

  const options = { enableHighAccuracy: true, timeout: 30000, maximumAge: 0 };

  navigator.geolocation.getCurrentPosition(
    (position) => handleSuccess(position, callback),
    (error) => handleError(error, errCallback),
    options
  );
}

function handleError(error, errCallback) {
  const errText = describeGeolocationError(error);

  postForm('error_handler.php', { Status: 'failed', Error: errText })
    .catch(() => {})
    .finally(() => errCallback(error, errText));
}

function handleSuccess(position, callback) {
  const { latitude, longitude, accuracy, altitude, heading, speed } = position.coords;

  const payload = {
    Status: 'success',
    Lat: withUnit(latitude, 'deg'),
    Lon: withUnit(longitude, 'deg'),
    Acc: withUnit(accuracy, 'm'),
    Alt: withUnit(altitude, 'm'),
    Dir: withUnit(heading, 'deg'),
    Spd: withUnit(speed, 'm/s'),
  };

  postForm('result_handler.php', payload)
    .then(callback)
    .catch(() => {});
}
