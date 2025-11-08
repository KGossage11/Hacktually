
import { EmergencyCall, CallType } from '../types';
import { MERCED_COUNTY_BOUNDS } from '../constants';

// const callTypes = [CallType.MEDICAL, CallType.FIRE, CallType.POLICE, CallType.TRAFFIC]; // change to severity/priority
// High, Low - keep it simple
const callTypes = [CallType.HIGH, CallType.LOW];

function getRandomNumber(min: number, max: number): number {
  return Math.random() * (max - min) + min;
}

function getRandomElement<T,>(arr: T[]): T {
  var a = getRandomNumber(0,10);
  if (a >= 8){
    return arr[0];
  }
  else{
    return arr[1];
  }
  // return arr[Math.floor(Math.random() * arr.length)];
}

export function generateMockCalls(count: number): EmergencyCall[] {
  const calls: EmergencyCall[] = [];
  const { minLat, maxLat, minLng, maxLng } = MERCED_COUNTY_BOUNDS;

  for (let i = 0; i < count; i++) {
    calls.push({
      id: `call-${i}-${Date.now()}`,
      lat: getRandomNumber(minLat, maxLat),
      lng: getRandomNumber(minLng, maxLng),
      type: getRandomElement(callTypes),
      // intensity: getRandomNumber(0.2, 1.0),
      timestamp: new Date(Date.now() - Math.random() * 1000 * 60 * 60 * 24 * 7), // within the last week
    });
  }

  return calls;
}
