import { useEffect, useState } from "react";
import { useSearchParams } from "react-router-dom";
import api from "../../api/axiosClient";
import BookingConfirmation from "../groups/BookingConfirmation";
import { formatLocalTime } from "../../utilities/dateTime";

const BookingConfirmationPage = () => {
  const [searchParams] = useSearchParams();
  const bookingId = searchParams.get("bookingId");
  const [booking, setBooking] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    if (!bookingId) {
      setError("Missing booking id");
      return;
    }
    api
      .get(`/api/bookings/${bookingId}/`)
      .then((res) => setBooking(res.data))
      .catch(() => setError("Booking not found"));
  }, [bookingId]);

  if (error) {
    return (
      <div className="booking-box">
        <div role="alert">{error}</div>
      </div>
    );
  }

  if (!booking) {
    return (
      <div className="booking-box">
        <h2>Loading...</h2>
      </div>
    );
  }

  const startDate = new Date(booking.time_slot);

  return (
    <div className="booking-box">
      <div className="conf-page-div">
        <BookingConfirmation
          selectedDateObj={startDate}
          selectedTime={formatLocalTime(startDate)}
          volunteerProps={{
            name: booking.volunteer_name,
            img: booking.volunteer_img,
          }}
          meetLink={booking.google_meet_link}
        />
      </div>
    </div>
  );
};

export default BookingConfirmationPage;
