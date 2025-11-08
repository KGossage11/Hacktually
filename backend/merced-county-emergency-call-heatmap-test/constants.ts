
import { CallType, CallTypeInfo } from './types';

// Approximate center of Merced County, CA
export const MERCED_COUNTY_CENTER: [number, number] = [37.2, -120.7];

// Bounding box for generating random points within Merced County
export const MERCED_COUNTY_BOUNDS = {
  minLat: 36.8,
  maxLat: 37.6,
  minLng: -121.3,
  maxLng: -120.0,
};

export const CALL_TYPES_INFO: CallTypeInfo[] = [
  // { type: CallType.MEDICAL, label: 'Medical', color: 'bg-blue-500' },
  // { type: CallType.FIRE, label: 'Fire', color: 'bg-red-500' },
  // { type: CallType.POLICE, label: 'Police', color: 'bg-yellow-500' },
  // { type: CallType.TRAFFIC, label: 'Traffic', color: 'bg-green-500' },
  { type: CallType.LOW, label: 'Low', color: 'bg-yellow-500' },
  { type: CallType.HIGH, label: 'High', color: 'bg-red-500' },
];
