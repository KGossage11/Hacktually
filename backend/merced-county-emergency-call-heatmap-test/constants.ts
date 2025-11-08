
import { CallType, CallTypeInfo } from './types';

// Approximate center of Merced County, CA
export const MERCED_COUNTY_CENTER: [number, number] = [37.306969, -120.481972];

// Bounding box for generating random points within Merced County
export const MERCED_COUNTY_BOUNDS = { // lat = y, lng = x
  // minLat: 37.25,
  minLat: MERCED_COUNTY_CENTER[0]-0.1,
  // maxLat: 37.35,
  maxLat: MERCED_COUNTY_CENTER[0]+0.1,
  // minLng: -120.6,
  minLng: MERCED_COUNTY_CENTER[1]-0.1,
  // maxLng: -120.3,
  maxLng: MERCED_COUNTY_CENTER[1]+0.1,
};

export const CALL_TYPES_INFO: CallTypeInfo[] = [
  // { type: CallType.MEDICAL, label: 'Medical', color: 'bg-blue-500' },
  // { type: CallType.FIRE, label: 'Fire', color: 'bg-red-500' },
  // { type: CallType.POLICE, label: 'Police', color: 'bg-yellow-500' },
  // { type: CallType.TRAFFIC, label: 'Traffic', color: 'bg-green-500' },
  { type: CallType.LOW, label: 'Low', color: 'bg-yellow-500' },
  { type: CallType.HIGH, label: 'High', color: 'bg-red-500' },
];
