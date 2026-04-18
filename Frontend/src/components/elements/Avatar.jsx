const Avatar = ({ src, name, className = "avatar", alt }) => (
  <img
    src={src}
    alt={alt ?? (name ? `Profile picture of ${name}` : "Profile picture")}
    className={className}
    referrerPolicy="no-referrer"
  />
);

export default Avatar;
