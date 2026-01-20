import { createSlice } from '@reduxjs/toolkit';

const initialState = {
  data: {
    hcp_name: "",
    interaction_type: "Meeting",
    date: "",
    time: "",
    attendees: "",
    topics_discussed: "",
    materials_shared: [],
    samples_distributed: [],
    sentiment: "Neutral",
    outcomes: "",
    follow_up_actions: []
  },
  loading: false,
  error: null
};

export const interactionSlice = createSlice({
  name: 'interaction',
  initialState,
  reducers: {
    updateInteractionData: (state, action) => {
      state.data = { ...state.data, ...action.payload };
    },
    resetInteraction: (state) => {
      state.data = initialState.data;
    },
    setLoading: (state, action) => {
      state.loading = action.payload;
    }
  },
});

export const { updateInteractionData, resetInteraction, setLoading } = interactionSlice.actions;

export default interactionSlice.reducer;
