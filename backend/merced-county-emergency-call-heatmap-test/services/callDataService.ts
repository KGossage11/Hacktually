import { EmergencyCall, CallType } from '../types';
import { HOTSPOTS, HOTSPOTS_NIGHT, SIGMA_DEVIATION } from '../constants';

function getRandomNumber(min: number, max: number): number {
  return Math.random() * (max - min) + min;
}

function getRandomGaussian(mean: number, stdDev: number): number {
  // Uses the Central Limit Theorem approximation
  let rand = 0;
  for (let i = 0; i < 6; i += 1) {
    rand += Math.random();
  }
  return mean + stdDev * (rand / 6 - 0.5) * 5; 
}

export const getWeightedRandomHotspot = () => {
  // Check if it's nighttime (7pm - 5am)
  const currentHour = new Date().getHours();
  const isNight = currentHour >= 19 || currentHour < 5;
  
  // Use appropriate hotspot set
  const hotspots = isNight ? HOTSPOTS_NIGHT : HOTSPOTS;
  
  let rand: number = Math.random();
  let cumulativeWeight: number = 0;
  
  for (const hotspot of hotspots) {
    cumulativeWeight += hotspot.weight;
    if (rand < cumulativeWeight) {
      return hotspot;
    }
  }
  
  return hotspots[hotspots.length - 1]; 
};

export const generateMockCalls = (count: number): EmergencyCall[] => {
  const calls: EmergencyCall[] = [];

  for (let i = 0; i < count; i++) {
    const hotspot = getWeightedRandomHotspot();
    
    // Generate clustered coordinates around the hotspot
    const lat = getRandomGaussian(hotspot.lat, SIGMA_DEVIATION);
    const lng = getRandomGaussian(hotspot.lng, SIGMA_DEVIATION);

    // Determine priority based on the hotspot's bias
    const isHighPriority = Math.random() < hotspot.highPriorityBias;
    const callType = isHighPriority ? CallType.HIGH : CallType.LOW;
    
    // Intensity for heatmap (high priority = more intense)
    const intensity = isHighPriority ? 0.8 : 0.4;

    calls.push({
      id: `call-${i}-${Math.random()}`, // Fixed: use Math.random() instead of Date.now()
      lat: lat,
      lng: lng,
      type: callType,
      intensity: intensity, 
      timestamp: new Date(Date.now() - Math.random() * 1000 * 60 * 60 * 24 * 7),
    });
  }

  return calls;
};